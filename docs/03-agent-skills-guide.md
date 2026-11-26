# Antigravity IDE Agent Skills Qo‘llanmasi

Ushbu hujjat loyihada **Antigravity IDE agent skillari** (`.agents/skills/`) qanday tuzilishi, qanday ishlashi va nima uchun kerakligini tushuntiradi.

---

## 1. Agent Skill nima?

**Agent Skill** — bu Antigravity coding agentiga loyihadagi ma’lum bir vazifani qanday bajarishni o‘rgatadigan modulli ko‘rsatmalar to‘plami.

Oddiy promptdan farqli o‘laroq, skill **Progressive Disclosure** (bosqichma-bosqich yuklash) tamoyili asosida ishlaydi:
1. Antigravity suhbat boshida faqat barcha skillarning `name` va `description` qismini ko‘radi (kontekstni to‘ldirmaydi).
2. Siz biror modul ustida ishlashni so‘raganingizda (masalan, *"Reading moduli uchun test generator yoz"*), agent mos skillni avtomatik tanlaydi va uning to‘liq `SKILL.md` faylini o‘qiydi.
3. Agar qo‘shimcha katta spetsifikatsiya yoki shablon kerak bo‘lsa, agent skill ichidagi `references/`, `examples/` yoki `scripts/` papkalariga murojaat qiladi.

---

## 2. Papka Tuzilmasi (Directory Structure)

Antigravity loyiha ildizidagi `.agents/skills/` papkasini avtomatik aniqlaydi:

```text
.agents/
└── skills/
    ├── reading-module/
    │   ├── SKILL.md           # Majburiy: YAML frontmatter + asosiy yo‘riqnoma
    │   ├── references/        # Ixtiyoriy: batafsil JSON sxemalar, IELTS qoidalari
    │   ├── examples/          # Ixtiyoriy: namuna kod yoki promptlar
    │   └── scripts/           # Ixtiyoriy: tekshiruv yoki generatsiya skriptlari
    ├── listening-module/
    │   └── SKILL.md
    ├── speaking-module/
    │   └── SKILL.md
    ├── writing-module/
    │   └── SKILL.md
    └── vocabulary-srs/
        └── SKILL.md
```

---

## 3. `SKILL.md` Fayl Formati

Har bir `SKILL.md` fayl boshida YAML frontmatter bo‘lishi shart:

```markdown
---
name: reading-module
description: >-
  Use this skill when designing, implementing, or testing the English Reading
  exercise generator, question types, or comprehension grading logic.
---

# Reading Module Skill

Bu yerda agent bajarishi kerak bo‘lgan aniq qadamlar, talablar va tekshiruv
usullari yoziladi.
```

### Muhim qoidalar:
- **`name`**: kichik harflar va defis (`-`) bilan yoziladi, papka nomi bilan bir xil bo‘lishi tavsiya etiladi (masalan, `reading-module`).
- **`description`**: eng muhim maydon! Uchinchi shaxsda (*"Use this skill when..."*) yoziladi. Agent aynan shu tavsifga qarab skillni ishga tushirish yoki tushirmaslikni hal qiladi.
- **Ixchamlik**: `SKILL.md` qisqa va aniq bo‘lishi kerak. Katta JSON sxemalar yoki uzun prompt namunalari `references/` papkasiga chiqarilib, `SKILL.md` dan ularga link beriladi.
- **Validation**: Har bir skill oxirida agent ishni tugatgach natijani qanday tekshirishi (schema validation, unit test, linter) ko‘rsatilishi kerak.

---

## 4. Ushbu Loyihadagi Skillar Xaritasi

| Skill nomi | Qachon ishga tushadi? | Asosiy vazifasi |
| :--- | :--- | :--- |
| `reading-module` | Reading generatori, savol turlari yoki tekshiruvi yozilganda | IELTS & CEFR matn va savol JSON sxemasi, prompt va baholash qoidalari |
| `listening-module` | Listening ssenariysi, TTS yoki transcript yozilganda | Dialog/monolog ssenariy tuzish, audio pipeline va transcript sinxronizatsiyasi |
| `speaking-module` | Speaking, STT yoki nutq baholash yozilganda | STT integratsiyasi, Part 1–3 suhbat oqimi va 4 mezonli rubrika |
| `writing-module` | Writing tekshiruvi yoki insho baholash yozilganda | IELTS Task 1/2 & CEFR rubrikasi, xatolar diff va band score hisoblash |
| `vocabulary-srs` | Lug‘at kartochkasi yoki SRS algoritmi yozilganda | So‘z ajratish, SM-2/FSRS takrorlash jadvali va kontekstual mashqlar |

---

## 5. Yangi Skill Qo‘shish Tartibi

1. `.agents/skills/<yangi-skill-nomi>/` papkasini yarating.
2. Ichiga `SKILL.md` qo‘shing (`name` va `description` frontmatteri bilan).
3. Kerak bo‘lsa `references/`, `examples/`, `scripts/` papkalarini qo‘shing.
4. Antigravity IDE da ushbu mavzuda topshiriq bering — agent skillni avtomatik ko‘radi va qo‘llaydi.
