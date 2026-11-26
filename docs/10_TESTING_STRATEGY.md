# 10 — Testing Strategy

## 1. Test Piramidasi

1. **Unit Tests (`tests/unit/`)**:
   - SRS algoritmi (SM-2 / FSRS interval hisobi).
   - IELTS Writing/Speaking ball yaxlitlash qoidasi (`.25 -> .5`, `.75 -> +1.0`).
   - Reading/Listening javob normalizatsiyasi va tekshiruvi.
   - Quota va subscription limit hisoblagichlari.
2. **Integration Tests (`tests/integration/`)**:
   - PostgreSQL repositorylar (test DB / transaction rollback bilan).
   - Redis FSM va rate-limiter.
   - To‘lov webhook imzo tekshiruvi va idempotency.
   - Mocked Gemini client orqali JSON schema validatsiyasi.
3. **Bot Flow Tests (`tests/e2e/`)**:
   - Telegram update simulyatsiyasi (`aiogram` test client / Dispatcher feed_update): `/start` -> Onboarding -> Reading -> Vocab save.
4. **AI Prompt Evaluation (`tests/evals/`)**:
   - Namuna IELTS essay va speaking transcriptlar to‘plami (golden dataset) ustida Gemini baholash aniqligi va JSON barqarorligini tekshirish.

---

## 2. Sifat Ko‘rsatkichlari (Quality Gates)
- Har bir PR / commitdan oldin barcha unit va integratsiya testlari **100% o‘tishi** shart.
- Biznes-logika (`services/`, `engines/`) uchun kamida **80%+ test coverage** maqsad qilinadi.
- CI da `pytest`, `ruff` (linter/formatter) va `mypy` (type check) avtomatik ishga tushadi.
