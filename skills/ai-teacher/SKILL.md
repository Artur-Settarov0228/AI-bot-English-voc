---
name: ai-teacher
description: >-
  Use this skill when implementing adaptive leveling, diagnostic placement tests,
  pedagogical feedback formatting, study plan recommendations, or persona
  prompts for the AI English Teacher.
---

# AI Teacher Skill

AI O‘qituvchi personasi, daraja aniqlash (Placement) va adaptiv o‘qitish mantiqini qurish skilli.

## Asosiy Manba
- `docs/05_AI_TEACHER_SPECIFICATION.md`

## Qadamlar

1. **Daraja Moslashuvi (Adaptive Leveling)**:
   - Foydalanuvchi `track` (`ielts` / `cefr`) va `current_level` ga qarab prompt parametrlari va izoh tilini moslang.
   - Oxirgi urinishlar natijasiga ko‘ra darajani oshirish yoki mustahkamlash tavsiyasini hisoblang.
2. **Diagnostic Placement**:
   - Qisqa diagnostik sessiya natijasidan aniq boshlang‘ich `A1–C2` yoki `Band` bahosini chiqaring.
3. **Pedagogik Feedback**:
   - Har bir javob 4 blokdan iborat bo‘lsin: Score Card -> Kuchli tomonlar -> Aniq tuzatishlar (`❌ -> ✅ + izoh`) -> Keyingi tavsiya (Vocab saqlash / keyingi mashq).

## Tekshiruv (Validation)

- `A1` dan `C2` gacha va `IELTS` rejimlari uchun feedback formati to‘g‘ri shakllanishini test qiling.
