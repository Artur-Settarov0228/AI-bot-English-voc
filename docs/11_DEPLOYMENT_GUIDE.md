# 11 — Deployment Guide

## 1. Muhitlar (Environments)
- **Local / Dev**: Docker Compose (`bot`, `worker`, `postgres`, `redis`), polling rejimi.
- **Staging**: Test bot tokeni, webhook, sandbox to‘lovlar.
- **Production**: Webhook rejimi (HTTPS + Reverse Proxy Nginx/Caddy), alohida worker konteynerlar, avtomatik DB backup.

---

## 2. Zarur Muhit O‘zgaruvchilari (`.env`)

```env
APP_ENV=production
BOT_TOKEN=...
BOT_WEBHOOK_URL=https://api.example.com/webhook/telegram
BOT_WEBHOOK_SECRET=...

DATABASE_URL=postgresql+asyncpg://user:pass@postgres:5432/english_ai
REDIS_URL=redis://redis:6379/0

GEMINI_API_KEY=...
GEMINI_MODEL_FAST=gemini-2.5-flash
GEMINI_MODEL_PRO=gemini-2.5-pro

S3_ENDPOINT=...
S3_BUCKET=english-ai-media
S3_ACCESS_KEY=...
S3_SECRET_KEY=...

PAYMENT_PROVIDER_SECRET=...
SENTRY_DSN=...
```

---

## 3. Deploy Qadamlari
1. Docker image build qilish (`docker build`).
2. Migratsiyalarni ishga tushirish (`alembic upgrade head`).
3. Bot va Worker servislarini yangilash (`docker compose up -d`).
4. Healthcheck (`/health`) va Telegram `getWebhookInfo` ni tekshirish.
5. Sentry / loglarda xato yo‘qligini tasdiqlash.

---

## 4. Backup va Monitoring
- PostgreSQL har kuni avtomatik `pg_dump` orqali zaxiralanadi (7–30 kunlik saqlash).
- Asosiy metrikalar: kunlik faol foydalanuvchilar (DAU), AI API kechikishi va xato foizi, kunlik Gemini token xarajati.
