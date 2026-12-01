> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

Sonde d'envoi de texte pour WeChat 4.x.

Conclusion : sur cette machine, la version 4.2.0.53 ignore toute entrée synthétique (SendInput / PostMessage / presse-papiers Ctrl+V) ; le script n'a donc aucun effet sur cette version. Seuls l'investigation et son résultat sont conservés.

## Utilisation

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

Dépendances : bibliothèque standard uniquement (Windows) ; WeChat doit être connecté et visible.
