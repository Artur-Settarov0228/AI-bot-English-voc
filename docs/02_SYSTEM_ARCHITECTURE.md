# 02 — System Architecture

## 1. Umumiy Arxitektura Sxemasi

```mermaid
flowchart LR
    TG["Telegram API (Webhook / Polling)"] --> BOT["Bot Transport Layer (aiogram)"]
    BOT --> MW["Middleware (Auth, RateLimit, Quota, Logging)"]
    MW --> APP["Application Services / Use Cases"]

    APP --> TEACH["AI Teacher Orchestrator"]
    APP --> MOD["Learning Modules (R / L / S / W / Vocab)"]
    APP --> BILL["Subscription & Billing Service"]

    TEACH --> GEM["Gemini Gateway (LLM / Audio / TTS)"]
    MOD --> GEM
    MOD --> CACHE["Redis (Cache, FSM, Queues)"]
    APP --> REPO["Repository Layer"]
    REPO --> PG["PostgreSQL"]
    MOD --> S3["Object Storage (Audio / Media)"]
    PAY["Payment Providers (Click/Payme/Telegram Stars/Stripe)"] --> BILL
```

---

## 2. Qatlamlar Mas’uliyati (Separation of Concerns)

1. **Transport Layer (`bot/`)**
   - Telegram update larni qabul qilish, FSM holatlarni boshqarish, klaviatura/xabarlarni render qilish.
   - Biznes-logika yozish taqiqlanadi — faqat `services/` ni chaqiradi.
2. **Middleware Layer (`bot/middlewares/`)**
   - Foydalanuvchini bazadan yuklash/yaratish, til sozlamasini ulash, obuna kvotasini tekshirish, rate limiting.
3. **Application / Service Layer (`services/`)**
   - Use-caselar: `StartReadingSession`, `SubmitWritingTask`, `EvaluateSpeakingAudio`, `ReviewVocabularyCard`, `ActivateSubscription`.
4. **AI & Teacher Layer (`ai/`)**
   - Prompt shablonlari, Gemini SDK wrapper, retry/fallback, structured JSON parser va AI Teacher adaptiv qarorlari.
5. **Data Access Layer (`db/repositories/`)**
   - PostgreSQL bilan ishlovchi asinxron repositorylar (SQLAlchemy / asyncpg).
6. **Background Workers (`workers/`)**
   - Og‘ir vazifalar: TTS audio generatsiyasi, uzoq Speaking/Writing tahlili, kunlik SRS eslatmalari.

---

## 3. Muhim Arxitektura Qarorlari

- **Modular Monolith (MVP -> Growth)**: Dastlab bitta kod bazasida aniq ajratilgan modullar (`reading`, `listening`, `speaking`, `writing`, `vocabulary`, `billing`). Keyinchalik yuklama oshganda workerlarni alohida servisga ajratish oson bo‘ladi.
- **Idempotency**: Telegram webhook va to‘lov callbacklarida takroriy so‘rovlar ikki marta yechib olish yoki ikki marta javob berishga olib kelmasligi kerak.
- **Media Lifecycle**: Foydalanuvchi ovozli xabarlari vaqtinchalik saqlanadi (yoki xohishga ko‘ra o‘chiriladi); keshlangan Listening audiolari esa `content_hash` bo‘yicha saqlanadi.
