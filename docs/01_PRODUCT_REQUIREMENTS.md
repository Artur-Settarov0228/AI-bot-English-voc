# 01 — Product Requirements Document (PRD)

## 1. Funksional Talablar (Functional Requirements)

### FR-01: Onboarding va Profil
- Til tanlash (interfeys tili: O‘zbek / Ingliz / Rus — MVP da O‘zbek + Ingliz).
- Maqsadni tanlash: `General English (CEFR)` yoki `IELTS (Academic / General)`.
- Qisqa daraja aniqlash testi (Placement Check) yoki darajani qo‘lda belgilash.
- Kunlik maqsad (masalan, kuniga 15 daqiqa / 10 ta so‘z) va eslatma vaqtini sozlash.

### FR-02: Reading Moduli
- Daraja va mavzu bo‘yicha matn generatsiya qilish.
- Savol turlari: `MCQ`, `True/False/Not Given`, `Matching Headings`, `Gap Fill`.
- Har bir javob uchun matndan iqtibos (`evidence_quote`) va tushuntirish ko‘rsatish.
- Matndagi notanish so‘zlarni `Vocabulary` ga saqlash.

### FR-03: Listening Moduli
- Dialog/monolog ssenariy va ko‘p ovozli TTS audio yaratish.
- IELTS Part 1–4 hamda CEFR A1–C2 formatlari.
- Audio yuborilgandan keyin savollarga javob olish, tekshiruvdan so‘ng to‘liq transcriptni ochish.

### FR-04: Speaking Moduli
- Telegram ovozli xabari (`.ogg`) orqali nutqni qabul qilish.
- Rejimlar: `CEFR Roleplay` va `IELTS Speaking (Part 1, 2, 3)`.
- Natija: Transcript + 4 mezon bo‘yicha baho (`Fluency`, `Lexical`, `Grammar`, `Pronunciation`) + `Better version`.

### FR-05: Writing Moduli
- Topshiriq berish: IELTS Task 1 (Academic/General), Task 2, CEFR Email/Essay.
- So‘zlar sonini tekshirish, 4 mezonli baho (`0.0–9.0` yoki `A1–C2`), jumlama-jumla xato tuzatish va `Model Answer`.

### FR-06: Vocabulary & SRS
- Barcha modullardan so‘z saqlash (`word`, `IPA`, `audio`, `meaning_uz`, `examples`, `collocations`).
- SM-2 / FSRS asosida kunlik takrorlash navbati (`Again`, `Hard`, `Good`, `Easy`).
- Faol mashqlar: Flashcard, Cloze test, AI gap tekshiruvi.

### FR-07: Statistika va Obuna
- Kunlik streak, bajarilgan mashqlar, o‘rtacha ball dinamikasi.
- Free va Pro tarif limitlarini boshqarish, to‘lov orqali Pro faollashtirish.

---

## 2. Nofunksional Talablar (Non-Functional Requirements)

| Toifa | Talab |
| :--- | :--- |
| **Performance** | Oddiy bot tugma javobi < 500 ms; LLM matnli javob < 8 s; Audio/Writing tahlili async navbatda < 20 s |
| **Availability** | 99.5% uptime; AI API uzilishida foydalanuvchiga tushunarli xabar va retry |
| **Scalability** | Stateless bot workerlar, Redis orqali FSM va rate-limit, PostgreSQL asosiy saqlash |
| **Cost Control** | Foydalanuvchi darajasi bo‘yicha kunlik token/audio kvotalar va TTS/Reading kesh |
| **Security** | PII ma’lumotlarni himoyalash, webhook signature verification, `.env` orqali maxfiy kalitlar |
| **Observability** | Strukturalangan JSON loglar, xato tracking (Sentry) va AI token/xarajat metrikalari |
