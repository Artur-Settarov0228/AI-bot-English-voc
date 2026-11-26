# English AI Teacher (`AI-bot-English-voc`)

Ingliz tilini (**IELTS** va **CEFR A1–C2**) Telegram bot orqali AI o‘qituvchi yordamida o‘rgatuvchi tizim loyihasi. Bot **Reading, Listening, Speaking, Writing** va **Vocabulary (SRS)** modullarini yagona adaptiv o‘quv tizimiga birlashtiradi.

---

## Loyiha Tuzilmasi

```text
AI-bot-English-voc/
├── AGENTS.md                  # Barcha AI coding agentlar uchun asosiy qoidalar
├── CLAUDE.md                  # Claude / assistant uchun tezkor yo‘riqnoma
├── README.md                  # Loyiha haqida umumiy ma’lumot
├── docs/                      # To‘liq mahsulot, arxitektura va texnik spetsifikatsiyalar (00–15)
├── skills/                    # Engineering va domen agent skillari (SKILL.md)
├── .agents/skills/            # O‘quv ko‘nikmalari bo‘yicha maxsus skillar
├── prompts/                   # Master, Implementation, Code Review va Debugging promptlari
└── implementation/            # Loyiha holati, vazifalar, qarorlar va changelog
```

---

## Hujjatlar (`docs/`)

| № | Hujjat | Mazmuni |
| :--- | :--- | :--- |
| 00 | [00_PROJECT_OVERVIEW.md](./docs/00_PROJECT_OVERVIEW.md) | Loyiha g‘oyasi, maqsadli auditoriya va qiymat taklifi |
| 01 | [01_PRODUCT_REQUIREMENTS.md](./docs/01_PRODUCT_REQUIREMENTS.md) | Funksional va nofunksional talablar (PRD) |
| 02 | [02_SYSTEM_ARCHITECTURE.md](./docs/02_SYSTEM_ARCHITECTURE.md) | Tizim arxitekturasi, qatlamlar va servislar |
| 03 | [03_DATABASE_DESIGN.md](./docs/03_DATABASE_DESIGN.md) | Ma’lumotlar bazasi jadvallari, ERD va indekslar |
| 04 | [04_AI_ARCHITECTURE.md](./docs/04_AI_ARCHITECTURE.md) | Gemini pipeline, STT/TTS, kesh va xarajat nazorati |
| 05 | [05_AI_TEACHER_SPECIFICATION.md](./docs/05_AI_TEACHER_SPECIFICATION.md) | AI O‘qituvchi personasi, adaptiv metodika va feedback |
| 06 | [06_TELEGRAM_BOT_SPECIFICATION.md](./docs/06_TELEGRAM_BOT_SPECIFICATION.md) | Telegram komandalar, menyular, FSM holatlar |
| 07 | [07_LEARNING_MODULES.md](./docs/07_LEARNING_MODULES.md) | Reading, Listening, Speaking, Writing va Vocabulary spetsifikatsiyasi |
| 08 | [08_SUBSCRIPTION_AND_PAYMENT.md](./docs/08_SUBSCRIPTION_AND_PAYMENT.md) | Tariflar, limitlar va to‘lov integratsiyasi |
| 09 | [09_SECURITY_REQUIREMENTS.md](./docs/09_SECURITY_REQUIREMENTS.md) | Xavfsizlik, maxfiylik, rate limiting va audit |
| 10 | [10_TESTING_STRATEGY.md](./docs/10_TESTING_STRATEGY.md) | Unit, integratsiya, AI eval va E2E test strategiyasi |
| 11 | [11_DEPLOYMENT_GUIDE.md](./docs/11_DEPLOYMENT_GUIDE.md) | Docker, CI/CD, muhit o‘zgaruvchilari va monitoring |
| 12 | [12_DEVELOPMENT_ROADMAP.md](./docs/12_DEVELOPMENT_ROADMAP.md) | Bosqichma-bosqich rivojlantirish yo‘l xaritasi |
| 13 | [13_CODING_STANDARDS.md](./docs/13_CODING_STANDARDS.md) | Kod uslubi, struktura, tipizatsiya va logging |
| 14 | [14_API_AND_DATA_CONTRACTS.md](./docs/14_API_AND_DATA_CONTRACTS.md) | Ichki DTO, Gemini JSON sxemalar va webhook kontraktlari |
| 15 | [15_DEFINITION_OF_DONE.md](./docs/15_DEFINITION_OF_DONE.md) | Vazifa yakunlanish mezonlari (DoD) |

---

## Agent Skillari (`skills/` & `.agents/`)

- `skills/` papkasida loyihani qurish bo‘yicha 11 ta muhandislik skilli (`project-orchestrator`, `architecture`, `database-engineering`, `telegram-bot`, `gemini-integration`, `ai-teacher`, `learning-modules`, `subscription-billing`, `testing-qa`, `security-review`, `deployment`) joylashgan.
- `.agents/skills.json` orqali Antigravity IDE `skills/` papkasidagi barcha skillarni avtomatik taniydi.
