---
name: writing-module
description: >-
  Use this skill when building or updating the English Writing module (IELTS
  Task 1 and Task 2 prompts, CEFR essays/emails, rubric-based grading, inline
  grammar corrections, and band score estimation).
---

# Writing Module Skill

Ushbu skill **Writing** moduli — topshiriq berish, insho/xatlarni tekshirish va batafsil tahlil qaytarish funksiyasini yaratish uchun mo‘ljallangan.

## Topshiriq turlari

- **General English (`A1`–`C2`)**: kundalik email, hikoya, fikr bildirish (60–200 so‘z).
- **IELTS Task 1**:
  - Academic: Line graph, Bar chart, Pie chart, Table, Process, Map (min 150 so‘z).
  - General: Formal / Semi-formal / Informal letter (min 150 so‘z).
- **IELTS Task 2**: Opinion, Discussion, Advantages/Disadvantages, Problem/Solution, Two-part essay (min 250 so‘z).

## Amalga oshirish bosqichlari

1. **Dastlabki tekshiruv (Pre-check)**:
   - So‘zlar sonini (`word_count`) hisoblang; IELTS da 150 / 250 so‘zdan kam bo‘lsa ogohlantirish va Task Response balliga ta’sirini inobatga oling.
2. **Rubrikali baholash (JSON Schema)**:
   - 4 ta mezon bo‘yicha 0.5 qadamli ball (`0.0`–`9.0`) yoki CEFR daraja:
     - `task_response` (savolga to‘liq javob berilganmi)
     - `coherence_cohesion` (paragraflar va bog‘lovchilar)
     - `lexical_resource` (so‘z boyligi va takrorlanmaslik)
     - `grammatical_range_accuracy` (murakkab strukturalar va xatolar)
   - `overall_band` (IELTS qoidasiga ko‘ra 4 ta mezon o‘rtachasini eng yaqin 0.5 ga yaxlitlash).
3. **Aniq tuzatishlar va tavsiyalar**:
   - `corrections[]`: `original_sentence`, `corrected_sentence`, `error_type`, `explanation_uz`.
   - `vocab_upgrades[]`: oddiy so‘zlar o‘rniga yuqori darajali ekvivalentlar (`vocabulary-srs` ga saqlash uchun tayyor).
   - `model_answer`: xuddi shu mavzu bo‘yicha Band 8.0+ / C1 namuna matn.

## Tekshiruv (Validation)

- `overall_band` hisobi IELTS yaxlitlash qoidasiga (`.25 -> .5`, `.75 -> keyingi butun`) mosligini unit test bilan tekshiring.
- Har bir `corrections` elementi foydalanuvchi matnidagi haqiqiy gapga mos kelishini tekshiring.
