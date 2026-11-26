# 13 — Coding Standards

## 1. Umumiy Qoidalar
- **Til va Typing**: Python 3.12+ (yoki tanlangan stack), barcha funksiyalar va DTO lar uchun qat’iy type hints (`mypy --strict` ga mos).
- **Async First**: I/O operatsiyalar (Telegram, PostgreSQL, Redis, Gemini, S3) to‘liq asinxron (`async/await`) yoziladi; bloklovchi `requests` yoki `time.sleep` ishlatilmaydi.
- **Formatlash va Linting**: `ruff format` va `ruff check` majburiy.

---

## 2. Papka va Modul Tuzilmasi (Clean Modular Layout)

```text
src/
├── config/          # Settings (pydantic-settings), logging
├── bot/             # Handlers, keyboards, middlewares, FSM states
├── services/        # Biznes-logika (use cases)
├── ai/              # Gemini client, promptlar, response schemas
├── modules/         # reading, listening, speaking, writing, vocabulary
├── billing/         # Tariflar, kvota, to‘lov provayderlari
├── db/              # SQLAlchemy models, repositories, alembic migrations
└── workers/         # Background tasks (TTS, reminders, async grading)
```

---

## 3. Kod Sifati Tamoyillari
- **Kichik va aniq funksiyalar**: bitta funksiya bitta mas’uliyatni bajaradi; chuqur `if/else` o‘rniga early return ishlatiladi.
- **No Duplication**: umumiy AI chaqiruv, xato ushlash va Telegram xabar bo‘lish mantiqlari helperlarda jamlanadi.
- **Structured Logging**: `print()` taqiqlanadi; `structlog` / `logging` orqali `user_id`, `module`, `trace_id` bilan JSON log yoziladi.
- **Xatolarni yutmaslik**: `except Exception: pass` taqiqlanadi; har bir xato loglanadi va kerakli domain exceptionga o‘giriladi.
