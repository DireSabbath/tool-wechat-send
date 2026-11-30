"""通过 UI 键盘模拟向本机微信 4.x 发送文本消息。

用法:
    python wechat_send.py 联系人 "消息内容"        # 发送
    python wechat_send.py --dry-run 联系人 "内容"  # 只输入不发送，截图见 tmp/

依赖: 仅标准库 (Windows)。微信需已登录并保持可显示。
原理: 微信 4.x 不暴露 UI Automation，只能靠焦点 + 键盘事件。

注意: 本机微信 4.2.0.53 实测忽略一切合成输入（SendInput / PostMessage /
剪贴板 Ctrl+V），本脚本在其上不会生效。详见对话里的排查结论。
"""
import ctypes, ctypes.wintypes as wt, sys, time, argparse
from pathlib import Path

u32 = ctypes.windll.user32
try:
    u32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))  # 物理像素坐标
except Exception:
    pass

ULONG_PTR = ctypes.c_size_t


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", wt.LONG), ("dy", wt.LONG), ("mouseData", wt.DWORD),
                ("dwFlags", wt.DWORD), ("time", wt.DWORD), ("dwExtraInfo", ULONG_PTR)]


class INPUT(ctypes.Structure):
    """x64 下必须是 40 字节，SendInput 只认这个尺寸。"""
    class _U(ctypes.Union):
        _fields_ = [("ki", KEYBDINPUT), ("mi", MOUSEINPUT)]
    _anonymous_ = ("u",)
    _fields_ = [("type", wt.DWORD), ("u", _U)]


KEYEVENTF_KEYUP, KEYEVENTF_UNICODE = 0x0002, 0x0004
VK_CONTROL, VK_RETURN, VK_ESCAPE, VK_F = 0x11, 0x0D, 0x1B, 0x46


def key(vk, up=False):
    inp = INPUT(type=1)
    inp.ki = KEYBDINPUT(vk, 0, KEYEVENTF_KEYUP if up else 0, 0, 0)
    if u32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT)) != 1:
        raise OSError(ctypes.GetLastError(), "SendInput 失败")


def press(vk):
    key(vk); key(vk, True)
    time.sleep(0.05)


def ctrl(vk):
    key(VK_CONTROL); press(vk); key(VK_CONTROL, True)
    time.sleep(0.1)


def text(s):
    """逐字符发送，不经过输入法/剪贴板；带人类打字节奏。"""
    import random
    for ch in s:
        if ch == "\n":
            press(VK_RETURN); continue
        inp = INPUT(type=1)
        inp.ki = KEYBDINPUT(0, ord(ch), KEYEVENTF_UNICODE, 0, 0)
        u32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))
        inp.ki.dwFlags = KEYEVENTF_UNICODE | KEYEVENTF_KEYUP
        u32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))
        time.sleep(random.uniform(0.05, 0.13))
        if random.random() < 0.08:
            time.sleep(random.uniform(0.2, 0.5))


def click(x, y):
    """拟人鼠标：贝塞尔轨迹移动后点击。"""
    import random
    p = wt.POINT(); u32.GetCursorPos(ctypes.byref(p))
    x0, y0 = p.x, p.y
    mx, my = (x0 + x) // 2 + random.randint(-60, 60), (y0 + y) // 2 + random.randint(-40, 40)
    steps = 18
    for i in range(1, steps + 1):
        t = i / steps
        u32.SetCursorPos(int((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x),
                         int((1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y))
        time.sleep(random.uniform(0.006, 0.018))
    time.sleep(random.uniform(0.08, 0.18))
    u32.mouse_event(2, 0, 0, 0, 0)
    time.sleep(random.uniform(0.06, 0.12))
    u32.mouse_event(4, 0, 0, 0, 0)


def require_foreground(hwnd):
    """安全闸：微信不在前台就中止，避免按键打到别的窗口。"""
    if u32.GetForegroundWindow() != hwnd:
        sys.exit("微信不在前台，已中止（避免把按键打到别的窗口）")


def find_windows():
    """返回 [(hwnd, pid, title)], 只含 Weixin.exe 的 Qt 主窗口。"""
    import subprocess
    out = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Weixin.exe", "/FO", "CSV", "/NH"],
                         capture_output=True).stdout.decode("mbcs", "ignore")
    pids = {int(line.split('","')[1]) for line in out.splitlines() if '","' in line}
    found = []

    @ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    def cb(hwnd, _):
        pid = wt.DWORD()
        u32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        if pid.value in pids:
            buf = ctypes.create_unicode_buffer(256)
            u32.GetClassNameW(hwnd, buf, 256)
            if buf.value.startswith("Qt") and "QWindowIcon" in buf.value:
                t = ctypes.create_unicode_buffer(256)
                u32.GetWindowTextW(hwnd, t, 256)
                found.append((hwnd, pid.value, t.value, bool(u32.IsWindowVisible(hwnd))))
        return True
    u32.EnumWindows(cb, 0)
    return found


def focus(hwnd):
    """抢前台必须 attach 到“当前前台窗口”所在线程，否则被前台锁挡掉。"""
    u32.ShowWindow(hwnd, 9)  # SW_RESTORE，窗口在托盘时先恢复
    time.sleep(0.3)
    fg = u32.GetForegroundWindow()
    if fg == hwnd:
        return True
    tid = u32.GetWindowThreadProcessId(fg, None)
    me = ctypes.windll.kernel32.GetCurrentThreadId()
    u32.AttachThreadInput(me, tid, True)
    u32.BringWindowToTop(hwnd)
    u32.SetForegroundWindow(hwnd)
    u32.AttachThreadInput(me, tid, False)
    time.sleep(0.5)
    return u32.GetForegroundWindow() == hwnd


def screenshot(path):
    from PIL import ImageGrab
    ImageGrab.grab(all_screens=True).save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("contact")
    ap.add_argument("message", nargs="?", default="")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--pid", type=int, help="多开时指定微信进程 pid")
    a = ap.parse_args()

    wins = [w for w in find_windows() if w[3]] or find_windows()
    if a.pid:
        wins = [w for w in wins if w[1] == a.pid]
    if not wins:
        sys.exit("找不到微信窗口（Weixin.exe 未运行？）")
    hwnd, pid, title, _ = wins[0]
    print(f"窗口 {hwnd} pid={pid} title={title}")

    if not focus(hwnd):
        sys.exit("无法把微信切到前台")
    require_foreground(hwnd)

    ctrl(VK_F)
    time.sleep(0.8)
    text(a.contact)
    time.sleep(1.0)
    press(VK_RETURN)   # 选中搜索第一条结果，打开会话
    time.sleep(1.2)

    require_foreground(hwnd)
    r = wt.RECT(); u32.GetWindowRect(hwnd, ctypes.byref(r))
    click(r.left + int((r.right - r.left) * 0.62), r.top + int((r.bottom - r.top) * 0.79))
    time.sleep(0.5)

    text(a.message)
    time.sleep(0.4)
    if a.dry_run:
        shot = str(Path(__file__).with_name("dry-run.png"))
        screenshot(shot)
        press(VK_ESCAPE)
        print(f"dry-run: 已输入未发送，截图 {shot}")
    else:
        press(VK_RETURN)
        print("已发送")


if __name__ == "__main__":
    main()
