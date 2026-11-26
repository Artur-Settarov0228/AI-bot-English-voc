# IMPLEMENTATION PROMPT

Quyidagi vazifani **English AI Teacher** loyihasi standartlari asosida amalga oshiring:

## Vazifa
`<VAZIFA_TAVSIFI>`

## Majburiy Qadamlar
1. `implementation/TASKS.md` dan bog‘liq vazifani va `docs/` dan tegishli spetsifikatsiyani o‘qing.
2. Mos `skills/<nom>/SKILL.md` ko‘rsatmalariga amal qiling.
3. Kontraktlarni `docs/14_API_AND_DATA_CONTRACTS.md` bilan solishtiring.
4. Implementatsiya qiling:
   - Zarur bo‘lsa Alembic migratsiyasi + DB repository
   - Biznes-logika (`services/` / `modules/`)
   - Gemini integration (`ai/`)
   - Telegram handler / UI (`bot/`)
5. Unit va integratsiya testlarini yozing hamda `pytest`, `ruff`, `mypy` ni ishga tushiring.
6. `docs/15_DEFINITION_OF_DONE.md` bo‘yicha tekshirib, `implementation/TASKS.md` va `CHANGELOG.md` ni yangilang.
