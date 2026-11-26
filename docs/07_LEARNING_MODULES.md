# 07 — Learning Modules Specification

Ushbu hujjat 5 ta asosiy o‘quv modulining metodik va texnik spetsifikatsiyasini belgilaydi.

---

## 1. Reading Moduli
- **Rejimlar**: CEFR (`A1–C2`, 150–600 so‘z) va IELTS Reading (`Part 1–3`, 600–900 so‘z).
- **Savol turlari**: `MCQ`, `True/False/Not Given`, `Yes/No/Not Given`, `Matching Headings`, `Summary Completion`.
- **Tekshiruv**: Har bir savol uchun `evidence_quote` (matndan aniq jumla) va o‘zbekcha izoh.
- **Vocab Link**: Matndagi 5–8 ta muhim so‘z (`key_vocabulary`) avtomatik ajratilib, saqlash tugmasi bilan chiqadi.

---

## 2. Listening Moduli
- **Rejimlar**: CEFR kundalik dialoglar va IELTS Listening `Part 1–4`.
- **Audio Generatsiya**:
  - Ssenariyda har bir speaker alohida ovoz profiliga ega (`uk_female`, `us_male`, va h.k.).
  - Segmentlar orasiga tabiiy pauza (`pause_ms`) qo‘shiladi.
- **Oqim**: Audio (`.ogg` voice / `.mp3`) yuboriladi -> foydalanuvchi savollarga javob beradi -> tekshiruvdan keyin to‘liq transcript va xato qilingan joydagi jumla ko‘rsatiladi.

---

## 3. Speaking Moduli
- **Rejimlar**:
  - `CEFR Roleplay`: hayotiy vaziyatlar (ish suhbati, sayohat, restoran, shifokor).
  - `IELTS Simulator`: Part 1 (qisqa savollar), Part 2 (Cue Card + monolog), Part 3 (tahliliy muhokama).
- **Baholash (4 mezon)**:
  1. `Fluency & Coherence`
  2. `Lexical Resource`
  3. `Grammatical Range & Accuracy`
  4. `Pronunciation`
- **Natija**: Transcript, ball (`Band` / `CEFR`), `Better version`, talaffuz va grammatika izohlari hamda keyingi follow-up savol.

---

## 4. Writing Moduli
- **Rejimlar**:
  - CEFR Email / Story / Opinion Paragraph.
  - IELTS Task 1 (Academic grafik/jarayon/xarita; General xat — min 150 so‘z).
  - IELTS Task 2 (Opinion, Discussion, Advantage/Disadvantage, Problem/Solution — min 250 so‘z).
- **Baholash**: `Task Response`, `Coherence & Cohesion`, `Lexical Resource`, `Grammatical Range & Accuracy` + IELTS yaxlitlash qoidasi bo‘yicha `overall_band`.
- **Qo‘shimcha**: Jumlama-jumla tuzatishlar, `vocab_upgrades` va `Model Answer`.

---

## 5. Vocabulary & SRS Moduli
- **Word Card**: `lemma`, `part_of_speech`, `ipa`, `audio_url`, `meaning_uz`, `definition_en`, `examples[]`, `collocations[]`.
- **SRS Algoritmi (SM-2 / FSRS)**: Foydalanuvchi bahosiga (`Again / Hard / Good / Easy`) ko‘ra `interval_days`, `ease_factor`, `next_review_at` yangilanadi.
- **Mashqlar**:
  - Flashcard review
  - Context Cloze (gap ichida to‘ldirish)
  - Sentence Builder (foydalanuvchi so‘z bilan gap tuzadi, AI tekshiradi)
