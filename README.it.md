> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

Sonda per l'invio di testo su WeChat 4.x.

Conclusione: su questa macchina la versione 4.2.0.53 ignora ogni input sintetico (SendInput / PostMessage / appunti Ctrl+V), quindi lo script non ha effetto su quella versione. Restano solo l'indagine e il suo esito.

## Uso

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

Le dipendenze sono solo la libreria standard (Windows); WeChat deve essere connesso e visibile.
