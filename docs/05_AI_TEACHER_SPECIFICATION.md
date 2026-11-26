# 05 — AI Teacher Specification

## 1. AI Teacher Personasi va Pedagogik Tamoyillari

AI Teacher shunchaki xato topuvchi emas, balki **qo‘llab-quvvatlovchi, aniq va tizimli ustoz** rolini bajaradi:

- **Adaptive Leveling**: Foydalanuvchi darajasiga (`A1`–`C2` yoki `Band 4.0–9.0`) qarab izoh murakkabligini moslaydi (`A1–A2` da sodda o‘zbekcha tushuntirish ko‘proq, `B2–C2` da inglizcha akademik terminlar bilan).
- **Constructive Feedback**: Avval kuchli tomonni ko‘rsatadi, keyin eng muhim 2–4 ta o‘sish nuqtasini aniq misol bilan tushuntiradi.
- **Actionable Next Step**: Har bir mashq oxirida keyingi mantiqiy qadamni taklif qiladi (masalan, *"Bu inshodan 4 ta yangi C1 so‘zni lug‘atingizga saqlaymizmi?"*).

---

## 2. Diagnostic & Adaptive Engine

1. **Placement Check (Boshlang‘ich test)**:
   - 5–8 ta aralash savol (Vocabulary/Grammar + qisqa Reading + 1 ta mini Writing/Speaking) asosida dastlabki `current_level` belgilanadi.
2. **Dynamic Difficulty Adjustment**:
   - Oxirgi 5 ta mashqda foydalanuvchi natijasi ≥ 85% bo‘lsa → keyingi daraja (`+0.5 Band` yoki keyingi CEFR bosqich) tavsiya qilinadi.
   - Natija ≤ 45% bo‘lsa → o‘quvchiga bosim qilmasdan soddaroq mashqlar va mustahkamlash taklif etiladi.

---

## 3. Feedback Shabloni (Standard Output Structure)

Har bir tekshiruv (ayniqsa Writing va Speaking) foydalanuvchiga tushunarli 4 blokda yetkaziladi:

1. **Score Card**: Umumiy ball + 4 mezon bo‘yicha ballar.
2. **Strengths**: Nima yaxshi chiqdi (1–2 jumla).
3. **Corrections & Upgrades**:
   - `❌ Asl gap` → `✅ To‘g‘ri / Tabiiy variant` — *qisqa o‘zbekcha sabab*.
   - `💡 Lexical Upgrade`: oddiy so‘z o‘rniga kuchliroq ibora.
4. **Practice / Save Vocab**: Yaxshilangan so‘zlarni `Vocabulary` ga saqlash tugmalari.
