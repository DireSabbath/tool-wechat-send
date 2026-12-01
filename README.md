# wechat-send

> [English](README.en.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

微信 4.x 文本发送探针。

结论：本机 4.2.0.53 忽略一切合成输入（SendInput / PostMessage / 剪贴板 Ctrl+V），脚本在该版本不生效，仅保留排查过程与结论。

## 用法

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

依赖仅标准库（Windows），微信需已登录并置于可见状态。
