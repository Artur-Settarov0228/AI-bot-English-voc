# Project Tasks

Belgilar: `[ ]` Rejalashtirilgan | `[/]` Jarayonda | `[x]` Tayyor

---

## Phase 0: Documentation & Agent Setup
- [x] `AGENTS.md`, `CLAUDE.md`, `README.md` yaratish
- [x] `docs/00`–`15` to‘liq texnik va mahsulot hujjatlarini yozish
- [x] `skills/` ostida 11 ta muhandislik agent skillarini yaratish
- [x] `prompts/` va `implementation/` fayllarini yaratish

## Phase 1: Foundation & Core Bot
- [x] `pyproject.toml`, `docker-compose.yml`, `.env.example` konfiguratsiyasi
- [x] PostgreSQL modellar (`User`, `Profile`, `Content`, `Attempt`, `Vocab`) va `UserRepository`
- [x] `aiogram` bot skeleton, `/start`, `/menu`, Onboarding FSM va menyular
- [x] Gemini Gateway (`src/ai/client.py`) va structured JSON DTO lar (`src/ai/schemas.py`)
- [x] Loyiha arxitekturasi tekshirildi

## Phase 2: Reading & Vocabulary SRS
- [x] SuperMemo-2 (SM-2) Spaced Repetition algoritmi (`src/modules/vocabulary/srs.py`)
- [x] `VocabRepository` va `ContentRepository`
- [x] Reading engine + IELTS/CEFR generatori + `evidence_quote` tekshiruvi (`src/modules/reading/`)
- [x] Vocabulary service (so'zlarni saqlash va kunlik review navbati)
- [x] Telegram botda Reading mashqi (`src/bot/handlers/reading.py`)
- [x] Telegram botda Vocabulary kartochkalari va baholash (`src/bot/handlers/vocabulary.py`)
- [x] SM-2 algoritmi testlari (`tests/test_srs.py`)

## Phase 3: Writing & Speaking
- [x] IELTS band rounding algoritmi (`src/modules/writing/scoring.py`)
- [x] Writing Engine va Service (4 mezonli rubrika, xato diff, vocab upgrades, model answer)
- [x] Speaking Engine va Service (nutq tahlili, 4 mezon, better version, pronunciation tips)
- [x] Telegram botda Writing insho tekshiruvi (`src/bot/handlers/writing.py`)
- [x] Telegram botda Speaking ovozli xabar qabul qilish va tahlil (`src/bot/handlers/speaking.py`)
- [x] Band score rounding unit testlari (`tests/test_writing_scoring.py`)

## Phase 4: Listening & AI Teacher Polish
- [ ] Listening multi-speaker ssenariy + TTS audio synthesis + keshlash
- [ ] AI Teacher adaptiv daraja tavsiyasi va `/progress` statistikasi

## Phase 5: Monetization, Security & Launch
- [ ] `plans`, `subscriptions`, `payments`, `daily_usage` va to‘lov webhooklari
- [ ] Security audit (`09_SECURITY_REQUIREMENTS.md`) va load/eval testlar
- [ ] Staging va Production deploy (`11_DEPLOYMENT_GUIDE.md`)
