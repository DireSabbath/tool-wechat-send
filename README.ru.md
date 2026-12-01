> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

Зонд отправки текста для WeChat 4.x.

Вывод: на этой машине версия 4.2.0.53 игнорирует любой синтетический ввод (SendInput / PostMessage / буфер обмена Ctrl+V), поэтому скрипт в этой версии не работает. Сохранены только ход расследования и его результат.

## Использование

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

Зависимости — только стандартная библиотека (Windows); WeChat должен быть в системе с выполненным входом и видимым.
