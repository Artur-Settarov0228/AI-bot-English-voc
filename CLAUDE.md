# CLAUDE.md — Claude & Coding Assistant Instructions

Ushbu loyiha bilan ishlashda birinchi navbatda [AGENTS.md](./AGENTS.md) qoidalariga amal qiling.

---

## Tezkor Kontekst

- **Loyiha**: English AI Teacher Telegram Bot (Reading, Listening, Speaking, Writing, Vocabulary/SRS).
- **Yo‘nalishlar**: IELTS (Band 4.0–9.0) va General English (CEFR A1–C2).
- **AI Dvigatel**: Google Gemini API (matn generatsiya, multimodal audio/STT, TTS va baholash).
- **Monetizatsiya**: Obuna va to‘lov tizimi (`docs/08_SUBSCRIPTION_AND_PAYMENT.md`).

---

## Ishlash Qoidalari

1. **Vazifa boshlashdan oldin**:
   - `implementation/PROJECT_STATUS.md` va `implementation/TASKS.md` ni ko‘ring.
   - Tegishli `docs/` hujjati hamda `skills/<nom>/SKILL.md` ni o‘qing.
   - Kerak bo‘lsa `prompts/IMPLEMENTATION_PROMPT.md` shablonidan foydalaning.
2. **Kod o‘zgartirishda**:
   - Modul chegaralarini buzmang (`telegram-bot` <-> `services` <-> `ai/gemini` <-> `repositories`).
   - Har bir yangi endpoint/handler/service uchun test yozing (`docs/10_TESTING_STRATEGY.md`).
   - `docs/14_API_AND_DATA_CONTRACTS.md` dagi JSON/DTO shartnomalarini buzmasdan o‘zgartiring.
3. **Vazifa tugaganda**:
   - Testlar va linterni ishga tushiring (`docs/15_DEFINITION_OF_DONE.md`).
   - `implementation/TASKS.md`, `implementation/PROJECT_STATUS.md` va `implementation/CHANGELOG.md` ni yangilang.
