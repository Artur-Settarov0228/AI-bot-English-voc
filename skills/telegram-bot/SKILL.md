---
name: telegram-bot
description: >-
  Use this skill when building Telegram bot handlers, keyboards, FSM states,
  middlewares, callback routing, or message formatting using aiogram.
---

# Telegram Bot Skill

Telegram bot interfeysi, komandalar, inline tugmalar va FSM oqimlarini yaratish skilli.

## Asosiy Manba
- `docs/06_TELEGRAM_BOT_SPECIFICATION.md`

## Qadamlar

1. **Router va Handlerlar**:
   - Har bir modul uchun alohida `Router` (`bot/handlers/reading.py`, `writing.py`, va h.k.).
   - Handlerlar faqat inputni ajratib oladi, `services/` ni chaqiradi va natijani chiroyli formatlaydi.
2. **Middlewarelar**:
   - Auth/User registration, i18n (`ui_language`), RateLimit (Redis) va Quota check middlewarelarini to‘g‘ri tartibda ulang.
3. **Telegram Cheklovlari**:
   - Xabar > 4096 belgi bo‘lsa `split_message()` bilan bo‘ling.
   - `callback_data` 64 baytdan oshmasin (`CallbackData` factory ishlating).
   - Ovozli xabarlarni yuklashdan oldin `voice.duration` va `voice.file_size` ni tekshiring.
4. **Feedback UX**:
   - Uzoq AI amallarida `ChatAction.TYPING` / `UPLOAD_VOICE` va progress xabaridan foydalaning.

## Tekshiruv (Validation)

- Barcha handler oqimlari uchun `Dispatcher.feed_update` orqali test yozing va callback data uzunligini tekshiring.
