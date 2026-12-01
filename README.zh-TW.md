> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

微信 4.x 文字傳送探針。

結論：本機 4.2.0.53 會忽略一切合成輸入（SendInput / PostMessage / 剪貼簿 Ctrl+V），腳本在該版本不生效，僅保留排查過程與結論。

## 用法

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

相依僅標準函式庫（Windows），微信需已登入並置於可見狀態。
