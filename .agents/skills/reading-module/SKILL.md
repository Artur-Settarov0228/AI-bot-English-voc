---
name: reading-module
description: >-
  Use this skill when designing, implementing, prompting, or testing the English
  Reading module (IELTS Reading and CEFR A1-C2 passages, question types, answer
  validation, and evidence-based explanations).
---

# Reading Module Skill

Ushbu skill loyihada **Reading** modulini yaratish va rivojlantirish bo‘yicha ko‘rsatmalarni beradi.

## Qamrab olinadigan funksiyalar

1. **Daraja va Rejimlar**:
   - **General English (`A1`–`C2`)**: darajaga mos uzunlik (150–600 so‘z) va leksika.
   - **IELTS Reading (Academic / General)**: 600–900 so‘zli matn va imtihon formati.
2. **Savol turlari**:
   - `true_false_not_given` / `yes_no_not_given`
   - `multiple_choice`
   - `matching_headings`
   - `gap_fill` (summary / sentence completion)

## Amalga oshirish bosqichlari

1. **Strukturalangan chiqish (JSON Schema)**:
   - Har bir Reading mashqi quyidagi maydonlarga ega bo‘lishi shart:
     - `level` (`A1`–`C2` yoki `IELTS_BAND`)
     - `title`, `passage` (paragraflarga bo‘lingan: `A`, `B`, `C`...)
     - `questions[]`: `id`, `type`, `prompt`, `options` (agar bo‘lsa), `correct_answer`, `evidence_quote`, `explanation_uz`
     - `key_vocabulary[]`: matndan ajratilgan 5–8 ta muhim so‘z (`word`, `ipa`, `meaning_uz`, `context_sentence`)
2. **Javoblarni tekshirish**:
   - `gap_fill` uchun kichik/katta harf va bo‘shliqlarni normallashtiring (`strip().lower()`).
   - Har bir noto‘g‘ri javobda foydalanuvchiga matndan `evidence_quote` va o‘zbekcha tushuntirish ko‘rsating.
3. **Vocabulary integratsiyasi**:
   - `key_vocabulary` dagi so‘zlarni bir bosishda `vocabulary-srs` moduliga yuborish interfeysini ta’minlang.

## Tekshiruv (Validation)

- Generatsiya qilingan JSON da barcha `correct_answer` qiymatlari savol turiga mos ekanini tekshiring.
- `evidence_quote` matn (`passage`) ichida haqiqatan ham mavjudligini unit test bilan tasdiqlang.
