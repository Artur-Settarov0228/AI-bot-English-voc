# 12 — Development Roadmap

## Phase 1: Foundation & Core Bot (1–2-hafta)
- Repo, Docker Compose, PostgreSQL + Alembic, Redis sozlash.
- Telegram bot skeleton (`aiogram`), `/start`, Onboarding FSM, `users` va `user_profiles` DB jadvallari.
- Gemini Gateway (`ai/gemini_client.py`) + Structured JSON validatsiya.

## Phase 2: Reading & Vocabulary SRS (3–4-hafta)
- Reading moduli (CEFR A1–C2 + IELTS savol turlari, `evidence_quote`).
- `vocab_items` va `user_vocabulary` jadvallari, SM-2/FSRS algoritmi.
- Readingdan so‘z saqlash va kunlik `/vocab` takrorlash oqimi.

## Phase 3: Writing & Speaking (5–6-hafta)
- Writing moduli (IELTS Task 1/2 + CEFR, 4 mezonli rubrika, xatolar tuzatishi, Model Answer).
- Speaking moduli (Telegram voice qabul qilish, STT + multimodal tahlil, IELTS Part 1–3 & Roleplay).

## Phase 4: Listening & AI Teacher Polish (7-hafta)
- Listening moduli (multi-speaker ssenariy + TTS audio synthesis + Object Storage kesh + transcript).
- AI Teacher adaptiv daraja o‘zgartirish va `/progress` statistikasi.

## Phase 5: Monetization, Security & Launch (8-hafta)
- `plans`, `subscriptions`, `payments`, `daily_usage` va to‘lov provayderi webhooklari.
- Security review, load/eval testlar, Staging va Production deploy.
