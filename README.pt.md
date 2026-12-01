> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

Sonda de envio de texto para o WeChat 4.x.

Conclusão: nesta máquina, a versão 4.2.0.53 ignora toda entrada sintética (SendInput / PostMessage / área de transferência Ctrl+V), então o script não funciona nessa versão; ficam guardadas apenas a investigação e sua conclusão.

## Uso

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

As dependências são apenas a biblioteca padrão (Windows); o WeChat precisa estar conectado e visível.
