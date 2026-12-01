> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

Eine Sonde zum Senden von Text über WeChat 4.x.

Fazit: Auf diesem Rechner ignoriert Version 4.2.0.53 jede synthetische Eingabe (SendInput / PostMessage / Zwischenablage Ctrl+V), das Skript wirkt in dieser Version also nicht. Erhalten bleiben nur die Untersuchung und ihr Ergebnis.

## Verwendung

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

Abhängigkeiten: nur die Standardbibliothek (Windows); WeChat muss angemeldet und sichtbar sein.
