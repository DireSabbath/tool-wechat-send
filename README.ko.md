> [English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [Deutsch](README.de.md) | [Français](README.fr.md) | [日本語](README.ja.md) | [Português](README.pt.md) | [한국어](README.ko.md) | [العربية](README.ar.md) | [Русский](README.ru.md) | [Italiano](README.it.md)

# wechat-send

WeChat 4.x 텍스트 전송 프로브입니다.

결론: 이 PC의 4.2.0.53은 모든 합성 입력(SendInput / PostMessage / 클립보드 Ctrl+V)을 무시하므로 스크립트가 해당 버전에서는 동작하지 않습니다. 조사 과정과 결론만 남겨 둡니다.

## 사용법

```bash
python wechat_send.py 联系人 "消息内容"
python wechat_send.py --dry-run 联系人 "内容"   # 只输入不发送，截图到 tmp/
```

의존성은 표준 라이브러리뿐이며(Windows), WeChat은 로그인된 상태로 보여야 합니다.
