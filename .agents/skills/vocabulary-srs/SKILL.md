---
name: vocabulary-srs
description: >-
  Use this skill when implementing vocabulary extraction, word cards, contextual
  examples, collocations, or Spaced Repetition System (SM-2/FSRS) scheduling and
  review quizzes.
---

# Vocabulary & SRS Module Skill

Ushbu skill loyihaning **Vocabulary** va **Spaced Repetition System (SRS)** qismini loyihalash va kodlash uchun ishlatiladi.

## Asosiy vazifalar

1. **Boshqa modullardan so‘z yig‘ish**:
   - Reading, Listening, Speaking va Writing modullaridan kelgan so‘zlarni yagona `WordCard` modeliga saqlash.
2. **Smart Word Card tuzilmasi**:
   - `lemma` (asosiy shakl), `part_of_speech`, `ipa`, `audio_url`
   - `meaning_uz`, `definition_en`
   - `examples[]` (foydalanuvchi darajasiga mos kontekstual gaplar)
   - `collocations[]`, `synonyms[]`
3. **SRS Takrorlash Algoritmi (SM-2 / FSRS)**:
   - Har bir kartochka holati: `interval_days`, `ease_factor`, `repetitions`, `next_review_at`.
   - Foydalanuvchi bahosi (`Again / Hard / Good / Easy`) asosida keyingi takrorlash vaqtini hisoblash.
4. **Mashq turlari**:
   - **Flashcard**: so‘z -> tarjima/misol.
   - **Context Cloze**: gap ichidagi tushirib qoldirilgan so‘zni topish.
   - **Active Recall**: foydalanuvchi o‘rganayotgan so‘z bilan o‘zi gap tuzadi, AI grammatika va kontekst to‘g‘riligini tekshiradi.

## Tekshiruv (Validation)

- Bir xil `lemma` + `part_of_speech` qayta qo‘shilganda dublikat yaratilmasligini (upsert/deduplication) test qiling.
- SRS algoritmida `Again` bosilganda `interval_days` qayta nolga/1 kunga tushishini va `next_review_at` to‘g‘ri hisoblanishini unit test bilan tekshiring.
