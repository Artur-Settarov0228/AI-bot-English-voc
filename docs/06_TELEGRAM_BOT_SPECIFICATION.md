# 06 — Telegram Bot Specification

Bot kutubxonasi tavsiyasi: **Python + `aiogram 3.x`** (yoki ekvivalent async Telegram framework).

---

## 1. Asosiy Komandalar

| Komanda | Vazifasi |
| :--- | :--- |
| `/start` | Xush kelibsiz, ro‘yxatdan o‘tish yoki asosiy menyuni ochish |
| `/menu` | Asosiy bo‘limlar menyusi |
| `/reading` | Reading mashqini boshlash |
| `/listening` | Listening mashqini boshlash |
| `/speaking` | Speaking sessiyasini boshlash |
| `/writing` | Writing topshirig‘ini boshlash |
| `/vocab` | Kunlik SRS so‘z takrorlash va lug‘at |
| `/progress` | Statistika, streak va daraja dinamikasi |
| `/premium` | Tariflar, limitlar va Pro obuna |
| `/settings` | Yo‘nalish (IELTS/CEFR), daraja, til va eslatmalar |

---

## 2. Asosiy Menyu (Reply / Inline Navigation)

Asosiy menyu tugmalari:
- `📖 Reading` | `🎧 Listening`
- `🎙 Speaking` | `✍️ Writing`
- `🧠 Vocabulary (SRS)` | `📊 Progress`
- `💎 Premium` | `⚙️ Settings`

---

## 3. FSM (Finite State Machine) Holatlari

- `OnboardingState`: `choosing_language` -> `choosing_track` -> `choosing_level_or_test` -> `setting_daily_goal`
- `ReadingState`: `selecting_topic` -> `answering_questions` -> `reviewing_vocab`
- `ListeningState`: `selecting_part` -> `listening_and_answering` -> `viewing_transcript`
- `SpeakingState`: `selecting_mode` -> `awaiting_voice_part1` / `awaiting_voice_part2` / `awaiting_voice_part3`
- `WritingState`: `selecting_task` -> `awaiting_essay` -> `reviewing_feedback`
- `VocabState`: `reviewing_card` -> `awaiting_cloze_or_sentence`

---

## 4. UX Qoidalari

- **Typing / Recording Action**: AI ishlayotganda foydalanuvchiga `typing` yoki `upload_voice` statusi va `"⏳ Tahlil qilinmoqda..."` xabari ko‘rsatiladi; natija tayyor bo‘lgach xabar tahrirlanadi yoki yangi xabar yuboriladi.
- **Telegram Limitlari**:
  - Xabar uzunligi 4096 belgidan oshsa → mantiqiy bo‘laklarga bo‘lib yuborish (`split_message`).
  - Callback data 64 baytdan oshmasligi kerak → qisqa prefix va ID lardan foydalanish (`voc:add:<short_id>`).
- **Xatolarni Yumshoq Qayta Ishlash**: Ovozli xabar o‘rniga matn yuborilsa yoki juda uzun fayl kelsa, aniq yo‘riqnoma berish.
