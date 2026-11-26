---
name: learning-modules
description: >-
  Use this skill when implementing or updating any of the 5 core English
  learning engines: Reading, Listening, Speaking, Writing, and Vocabulary (SRS).
---

# Learning Modules Skill

5 ta asosiy o‘quv modulini (**Reading, Listening, Speaking, Writing, Vocabulary**) spetsifikatsiyaga muvofiq ishlab chiqish skilli.

## Asosiy Manbalar
- `docs/07_LEARNING_MODULES.md`
- `docs/14_API_AND_DATA_CONTRACTS.md`
- Qo‘shimcha domen skillari: `.agents/skills/{reading-module,listening-module,speaking-module,writing-module,vocabulary-srs}/SKILL.md`

## Qadamlar

1. **Reading**: Matn + savollar (`MCQ`, `T/F/NG`, `Matching`, `Gap Fill`) + `evidence_quote` + `key_vocabulary`.
2. **Listening**: Multi-speaker ssenariy + TTS audio synthesis + `content_hash` kesh + tekshiruvdan keyin transcript.
3. **Speaking**: Voice qabul qilish + STT/multimodal tahlil + 4 mezonli baho + `better_version` + follow-up savol.
4. **Writing**: So‘z limiti tekshiruvi + IELTS 4 mezonli rubrika (0.5 yaxlitlash) + xato diff + `vocab_upgrades` + `model_answer`.
5. **Vocabulary & SRS**: Barcha modullardan so‘z saqlash (`upsert`), SM-2/FSRS jadvali, Flashcard / Cloze / Sentence Builder mashqlari.

## Tekshiruv (Validation)

- Har bir modulning chiqish JSON i `docs/14_API_AND_DATA_CONTRACTS.md` sxemalariga mosligini Pydantic testlari bilan tekshiring.
- IELTS ball yaxlitlash va SRS interval hisobini unit test bilan tasdiqlang.
