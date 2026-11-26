---
name: testing-qa
description: >-
  Use this skill when writing unit tests, integration tests, Telegram bot E2E
  flow tests, AI prompt evaluations, or verifying Definition of Done.
---

# Testing & QA Skill

Tizim sifatini avtomatlashtirilgan testlar va AI eval orqali tekshirish skilli.

## Asosiy Manbalar
- `docs/10_TESTING_STRATEGY.md`
- `docs/15_DEFINITION_OF_DONE.md`

## Qadamlar

1. **Unit Testlar (`tests/unit/`)**:
   - SRS intervallari, IELTS band rounding, javob normalizatsiyasi va quota hisoblagichlarini test qiling.
2. **Integration Testlar (`tests/integration/`)**:
   - Repositorylar, Redis rate-limit, to‘lov webhooklari va mocked Gemini JSON parsingni tekshiring.
3. **Bot E2E (`tests/e2e/`)**:
   - Asosiy foydalanuvchi oqimlarini (`Onboarding -> Reading -> Vocab`) simulyatsiya qiling.
4. **Static Checks**:
   - `pytest`, `ruff check`, `ruff format --check` va `mypy` ni ishga tushiring.

## Tekshiruv (Validation)

- Barcha testlar xatosiz o‘tganini real buyruq natijasi bilan tasdiqlang; testlarni o‘tkazib yubormang (`skip` qilmang).
