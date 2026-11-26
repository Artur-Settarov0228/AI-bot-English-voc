# AI-bot-English-voc

Ingliz tilini o‘rganish uchun sun’iy intellekt (AI) asosidagi bot loyihasi. Loyiha **IELTS** hamda **General English (CEFR A1–C2)** yo‘nalishlarida quyidagi asosiy ko‘nikmalarni rivojlantirishga mo‘ljallangan:

- **Reading** — matnlarni o‘qish, tushunish va savollarga javob berish
- **Listening** — audio materiallarni tinglash, tahlil qilish va mashqlar bajarish
- **Speaking** — og‘zaki nutq, talaffuz, ravonlik va muloqot amaliyoti
- **Writing** — insho, xat va akademik yozuvlarni tekshirish hamda baholash
- **Vocabulary** — matn va nutqdan so‘zlar yig‘ish, kontekstda o‘rgatish va takrorlash (SRS)

---

## Hujjatlar (Documentation)

| Hujjat | Tavsif |
| :--- | :--- |
| [01-architecture.md](./docs/01-architecture.md) | Umumiy tizim arxitekturasi, AI pipeline va ma’lumotlar oqimi |
| [02-modules-spec.md](./docs/02-modules-spec.md) | Reading, Listening, Speaking, Writing va Vocabulary modullari spetsifikatsiyasi |
| [03-agent-skills-guide.md](./docs/03-agent-skills-guide.md) | Antigravity IDE uchun Agent Skills (`.agents/skills/`) tuzilmasi va ishlash qo‘llanmasi |

---

## Antigravity IDE Agent Skillari

Loyihani ishlab chiqishda Antigravity IDE agentiga yordam beradigan maxsus skillar `.agents/skills/` papkasida joylashgan:

- `.agents/skills/reading-module/SKILL.md` — Reading moduli va mashq generatorini qurish
- `.agents/skills/listening-module/SKILL.md` — Listening ssenariysi va TTS/audio oqimini qurish
- `.agents/skills/speaking-module/SKILL.md` — Speaking (STT + baholash) oqimini qurish
- `.agents/skills/writing-module/SKILL.md` — Writing tekshiruvi va rubrikali baholashni qurish
- `.agents/skills/vocabulary-srs/SKILL.md` — Vocabulary va Spaced Repetition (SRS) tizimini qurish

Batafsil ma’lumot uchun [Agent Skills qo‘llanmasi](./docs/03-agent-skills-guide.md) bilan tanishing.
