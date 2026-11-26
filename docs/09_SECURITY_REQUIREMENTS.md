# 09 — Security Requirements

## 1. Maxfiy Kalitlar va Konfiguratsiya
- Barcha token va API kalitlar (`BOT_TOKEN`, `GEMINI_API_KEY`, `DATABASE_URL`, `PAYMENT_SECRET`) faqat `.env` / Secret Manager orqali uzatiladi.
- `.env` fayli `.gitignore` ga kiritiladi; repozitoriyga faqat `.env.example` yuklanadi.

---

## 2. Webhook va To‘lov Xavfsizligi
- **Telegram Webhook**: `X-Telegram-Bot-Api-Secret-Token` headeri har bir so‘rovda tekshiriladi.
- **Payment Webhook**: Payme / Click / Stripe imzolari (HMAC / Basic Auth / Signature header) va summa/valyuta mosligi majburiy tekshiriladi.
- Barcha to‘lov callbacklarida `external_tx_id` bo‘yicha idempotency va server-tomonlama summa tekshiruvi bo‘ladi (client dan kelgan narxga ishonilmaydi).

---

## 3. Input Validation va Abuse Himoyasi
- **Rate Limiting (Redis)**:
  - Foydalanuvchi boshiga spam cheklovi (masalan, daqiqasiga maks. 20 ta update).
  - AI so‘rovlari uchun `daily_usage` kvotasi.
- **Media Cheklovlari**:
  - Speaking ovozli xabari hajmi va davomiyligi (masalan, maks. 5 MB / 180 soniya) yuklab olishdan oldin `file_size` / `duration` orqali tekshiriladi.
- **Prompt Injection Himoyasi**:
  - Foydalanuvchi matni `<student_submission>` teglari ichida izolyatsiya qilinadi; AI javobi qat’iy JSON sxema orqali parse qilinadi.

---

## 4. Ma’lumotlar Maxfiyligi (Privacy)
- Loglarda `BOT_TOKEN`, API kalitlar, to‘lov kartasi ma’lumotlari va shaxsiy yozishmalar niqoblanadi (`redacted`).
- Foydalanuvchi `/delete_my_data` so‘rasa, shaxsiy profil, audio fayllar va urinishlar tarixi o‘chirilishi/anonimizatsiya qilinishi kerak.
