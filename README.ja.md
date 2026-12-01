> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

WeChat 4.x 向けのテキスト送信プローブです。

結論：このマシンの 4.2.0.53 はあらゆる合成入力（SendInput / PostMessage / クリップボード Ctrl+V）を無視するため、スクリプトはこのバージョンでは効きません。調査の過程と結論のみを残しています。

## 使い方

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

依存は標準ライブラリのみ（Windows）。WeChat はログイン済みで表示されている必要があります。
