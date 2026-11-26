# AGENTS.md — AI Coding Agents Guidelines

Ushbu fayl **English AI Teacher** (`AI-bot-English-voc`) loyihasida ishlovchi barcha AI coding agentlar (Antigravity, Claude Code, Codex va boshqalar) uchun asosiy yo‘riqnomadir.

---

## 1. Loyiha Maqsadi

Telegram bot va AI Teacher tizimi orqali foydalanuvchilarga **IELTS** hamda **General English (CEFR A1–C2)** bo‘yicha **Reading, Listening, Speaking, Writing** va **Vocabulary (SRS)** ko‘nikmalarini o‘rgatuvchi mahsulot yaratish.

---

## 2. Majburiy Ish Tartibi (Workflow)

Har bir yangi vazifa yoki kod o‘zgarishidan oldin:
1. [implementation/PROJECT_STATUS.md](./implementation/PROJECT_STATUS.md) va [implementation/TASKS.md](./implementation/TASKS.md) holatini o‘qing.
2. Tegishli spetsifikatsiyani `docs/` papkasidan tekshiring (masalan, `02_SYSTEM_ARCHITECTURE.md`, `03_DATABASE_DESIGN.md`, `14_API_AND_DATA_CONTRACTS.md`).
3. Vazifaga mos skillni `skills/<skill-name>/SKILL.md` dan (yoki `.agents/skills/` dan) yuklang.
4. Kod yozishda [docs/13_CODING_STANDARDS.md](./docs/13_CODING_STANDARDS.md) va [docs/15_DEFINITION_OF_DONE.md](./docs/15_DEFINITION_OF_DONE.md) talablariga amal qiling.
5. Muhim arxitektura qarorlarini [implementation/DECISIONS.md](./implementation/DECISIONS.md) ga, bajarilgan ishlarni esa [implementation/CHANGELOG.md](./implementation/CHANGELOG.md) va `TASKS.md` ga yozing.

---

## 3. Arxitektura Qoidalari (Non-Negotiable)

- **Layered Separation**: Telegram handlerlar (`handlers/`) ichida biznes-logika yoki to‘g‘ridan-to‘g‘ri SQL/Gemini chaqiruvi bo‘lmasligi kerak. Barcha logika `services/` va `engines/` qatlamida yoziladi.
- **Structured AI Outputs**: Gemini API dan keladigan barcha mashq va baholash javoblari qat’iy schema (Pydantic / JSON Schema) bilan validatsiya qilinadi.
- **Security First**: API kalitlar, bot tokenlar va to‘lov secretlari hech qachon kodga hardcode qilinmaydi; webhook va payment callbacklar majburiy imzo tekshiruvidan o‘tadi ([docs/09_SECURITY_REQUIREMENTS.md](./docs/09_SECURITY_REQUIREMENTS.md)).
- **No Unverified Claims**: Testlar yugurtirilmasdan va tekshirilmasdan vazifa "tayyor" deb belgilanmaydi.

---

## 4. Hujjatlar va Skillar Xaritasi

- Arxitektura va spetsifikatsiyalar: `docs/00_PROJECT_OVERVIEW.md` – `docs/15_DEFINITION_OF_DONE.md`
- Agent skillari: `skills/*/SKILL.md` (va `.agents/skills/*/SKILL.md`)
- Ishchi promptlar: `prompts/`
- Loyiha holati va vazifalar: `implementation/`
