---
name: speaking-module
description: >-
  Use this skill when implementing or debugging the English Speaking module
  (STT voice transcription, IELTS Part 1-3 simulator, CEFR roleplay, and
  pronunciation/fluency/lexical/grammar scoring).
---

# Speaking Module Skill

Ushbu skill **Speaking** moduli — ovozli xabarni qabul qilish (STT), suhbatni boshqarish va nutqni baholash tizimini qurish uchun ishlatiladi.

## Rejimlar

1. **CEFR Roleplay (`A1`–`C2`)**: hayotiy vaziyatlar (aeroport, ish suhbati, shifokor, kafe) bo‘yicha bosqichma-bosqich dialog.
2. **IELTS Speaking Simulator**:
   - **Part 1**: 4–5 ta qisqa shaxsiy savol.
   - **Part 2**: Cue Card mavzusi + tayyorgarlik + 1–2 daqiqalik monolog.
   - **Part 3**: Part 2 mavzusiga bog‘liq abstrakt va tahliliy savollar.

## Amalga oshirish bosqichlari

1. **Audio qabul qilish va STT**:
   - Foydalanuvchi ovozini (`.ogg` / `.wav` / `.mp3`) STT dvigateliga yuboring.
   - Matn bilan birga (imkon bo‘lsa) so‘z darajasidagi ishonchlilik (`word_confidence`) va nutq davomiyligini (`duration_sec`) oling.
2. **4 mezonli baholash (Structured JSON)**:
   - `fluency_coherence`: pauza, takrorlanish, bog‘lovchilar (`score`, `comment_uz`)
   - `lexical_resource`: so‘z boyligi, kollokatsiyalar (`score`, `suggested_upgrades[]`)
   - `grammatical_range_accuracy`: xatolar va tuzatishlar (`score`, `corrections[]`)
   - `pronunciation`: tushunarlilik va muammoli so‘zlar (`score`, `mispronounced_words[]`)
   - `overall_band` / `cefr_level` va `better_version` (foydalanuvchi javobining tabiiyroq varianti).
3. **Navbatdagi savol (Conversational Loop)**:
   - Foydalanuvchi javobiga tayangan holda tabiiy follow-up savol bering; agar foydalanuvchi o‘zbekcha yordam so‘rasa, qisqa tushuntirib yana inglizcha suhbatga qaytaring.

## Tekshiruv (Validation)

- Bo‘sh yoki juda qisqa (< 1 soniya) audio yuborilganda tizim xato bermasdan qayta yozishni so‘rashini test qiling.
- Baholash JSON ida barcha 4 mezon va `better_version` mavjudligini schema validator bilan tekshiring.
