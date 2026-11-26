---
name: listening-module
description: >-
  Use this skill when building or modifying the English Listening module
  (dialogue/monologue script generation, TTS audio synthesis, IELTS Parts 1-4,
  CEFR A1-C2 listening tasks, and transcript/answer checking).
---

# Listening Module Skill

Ushbu skill **Listening** moduli — ssenariy tuzish, audio yaratish (TTS) va tinglab tushunishni tekshirish oqimini qurishda qo‘llaniladi.

## Qamrab olinadigan formatlar

- **General English (`A1`–`C2`)**: kundalik dialoglar, e’lonlar, qisqa hikoyalar.
- **IELTS Listening (`Part 1`–`Part 4`)**:
  - Part 1: 2 kishilik ijtimoiy dialog (raqamlar, ismlar, sanalar bilan).
  - Part 2: 1 kishilik ijtimoiy monolog.
  - Part 3: 2–3 kishilik akademik muhokama.
  - Part 4: Akademik ma’ruza (monolog).

## Amalga oshirish bosqichlari

1. **Ssenariy JSON formati**:
   - `segments[]`: `speaker_id`, `voice_profile` (masalan, `uk_female`, `us_male`), `text`, `pause_ms`.
   - `questions[]`: `id`, `type` (`multiple_choice`, `form_completion`, `map_labeling`), `correct_answer`, `timestamp_hint`, `explanation_uz`.
   - `transcript`: to‘liq matn va muhim iboralar ro‘yxati.
2. **TTS Audio Pipeline**:
   - Har bir `speaker_id` uchun alohida ovoz tanlang va segmentlarni pauza (`pause_ms`) bilan birlashtiring.
   - Natijaviy audioni keshlang (cache key: `topic + level + script_hash`), qayta TTS xarajatini kamaytiring.
   - Telegram/Web uchun mos format (`.ogg` opus yoki `.mp3`) yarating.
3. **Tekshiruv va Feedback**:
   - Foydalanuvchi javob berishidan oldin transcriptni yashiring; tekshiruvdan so‘ng transcript va xato qilingan joydagi aniq gapni ko‘rsating.

## Tekshiruv (Validation)

- Ssenariyda ko‘rsatilgan har bir `speaker_id` uchun ovoz profili belgilanganini tekshiring.
- `form_completion` javoblarida so‘zlar limiti (masalan, `NO MORE THAN TWO WORDS AND/OR A NUMBER`) saqlanganini test qiling.
