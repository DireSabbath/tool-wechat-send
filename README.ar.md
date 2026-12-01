> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

مسبار لإرسال النص عبر WeChat 4.x.

الخلاصة: في هذا الجهاز يتجاهل الإصدار 4.2.0.53 كل إدخال مُصطنع (SendInput / PostMessage / الحافظة Ctrl+V)، لذا لا يعمل السكربت على هذا الإصدار، ولم يبقَ سوى التحقيق ونتيجته.

## الاستخدام

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

الاعتماديات هي المكتبة القياسية فقط (Windows)، ويجب أن يكون WeChat مسجّل الدخول وظاهرًا.
