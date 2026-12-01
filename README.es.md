> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

Sonda de envío de texto para WeChat 4.x.

Conclusión: en esta máquina, la versión 4.2.0.53 ignora toda entrada sintética (SendInput / PostMessage / portapapeles Ctrl+V), así que el script no funciona en esa versión; solo se conservan la investigación y su conclusión.

## Uso

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

Las dependencias son solo la biblioteca estándar (Windows); WeChat debe estar iniciado con sesión y visible.
