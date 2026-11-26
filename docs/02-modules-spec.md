# Modullar Spetsifikatsiyasi

Ushbu hujjat botdagi 5 ta asosiy modulning funksional talablari, kirish/chiqish ma’lumotlari va baholash mezonlarini tavsiflaydi.

---

## 1. Reading Moduli

### Maqsad
Foydalanuvchining matnni tushunish, asosiy fikrni ajratish, detal topish va kontekstdan ma’no chiqarish ko‘nikmasini rivojlantirish.

### Qo‘llab-quvvatlanadigan formatlar
- **General English (A1–C2)**: qisqa hikoyalar, yangiliklar, maqolalar, kundalik matnlar (150–600 so‘z).
- **IELTS Reading**: Academic / General matnlar (600–900 so‘z) va klassik savol turlari:
  - `True / False / Not Given` va `Yes / No / Not Given`
  - `Multiple Choice`
  - `Matching Headings` / `Matching Information`
  - `Summary / Sentence Completion`

### Ishlash oqimi
1. Foydalanuvchi daraja (`A1–C2` yoki `IELTS`) va mavzuni tanlaydi.
2. AI matn + savollar + kalit javoblar + har bir javob uchun matndan asos (evidence quote) generatsiya qiladi.
3. Foydalanuvchi javob yuborganda tizim ballni hisoblaydi va har bir xato uchun aniq tushuntirish beradi.
4. Matndagi qiyin so‘zlarni `Vocabulary` moduliga yuborish imkoniyati taqdim etiladi.

---

## 2. Listening Moduli

### Maqsad
Turli aksent va tezlikdagi inglizcha nutqni eshitib tushunish ko‘nikmasini shakllantirish.

### Qo‘llab-quvvatlanadigan formatlar
- **General English (A1–C2)**: kundalik dialoglar, podkast parchalari, e’lonlar.
- **IELTS Listening**:
  - Part 1: Kundalik ijtimoiy dialog (2 kishi)
  - Part 2: Kundalik ijtimoiy monolog
  - Part 3: Akademik muhokama (2–3 kishi)
  - Part 4: Akademik ma’ruza (monolog)

### Ishlash oqimi
1. LLM ssenariy (dialog yoki monolog), speaker rollari, pauzalar va savollarni generatsiya qiladi.
2. TTS dvigateli ssenariyni audio faylga (`.mp3` / `.ogg`) aylantiradi.
3. Foydalanuvchi audioni tinglaydi (kerak bo‘lsa 0.85x / 1.0x tezlikda) va savollarga javob beradi.
4. Tekshiruvdan so‘ng to‘liq **transcript**, muhim iboralar va xatolar tahlili ko‘rsatiladi.

---

## 3. Speaking Moduli

### Maqsad
Og‘zaki nutqda ravonlik, talaffuz aniqligi, lug‘at boyligi va grammatik to‘g‘rilikni oshirish.

### Rejimlar
- **Free Conversation / Roleplay**: kafe, intervyu, sayohat, ish uchrashuvi kabi vaziyatlar.
- **IELTS Speaking Simulator**:
  - Part 1: Qisqa shaxsiy savol-javob (4–5 daqiqa)
  - Part 2: Cue Card (1 daqiqa tayyorgarlik + 1–2 daqiqa monolog)
  - Part 3: Mavzu yuzasidan chuqur tahliliy savollar

### Baholash mezonlari (IELTS Speaking Band Descriptors asosida)
1. **Fluency & Coherence** (ravonlik, pauzalar, fikr izchilligi)
2. **Lexical Resource** (so‘z boyligi, kollokatsiyalar, parafraz)
3. **Grammatical Range & Accuracy** (zamonlar, murakkab gaplar, xatolar)
4. **Pronunciation** (STT ishonchlilik ko‘rsatkichi, so‘z urg‘usi va tushunarlilik)

### Chiqish formati
- Foydalanuvchi nutqining matni (transcript)
- Umumiy va 4 mezon bo‘yicha ball (masalan, `Band 6.5` yoki `B2`)
- Tabiiyroq (native-like) qayta yozilgan variant (`Better version`)
- Aniq talaffuz va grammatika tuzatishlari

---

## 4. Writing Moduli

### Maqsad
Yozma fikrni mantiqiy, grammatik jihatdan to‘g‘ri va boy uslubda ifodalashni o‘rgatish.

### Qo‘llab-quvvatlanadigan topshiriqlar
- **General English (A1–C2)**: xat yozish (formal/informal email), qisqa hikoya, fikr-mulohaza (opinion paragraph).
- **IELTS Writing**:
  - Task 1 (Academic): grafik, jadval, xarita, jarayon tasviri (kamida 150 so‘z).
  - Task 1 (General): formal, semi-formal, informal xat (kamida 150 so‘z).
  - Task 2: esse (Opinion, Discussion, Advantage/Disadvantage, Problem/Solution — kamida 250 so‘z).

### Baholash mezonlari
1. **Task Achievement / Task Response**
2. **Coherence & Cohesion**
3. **Lexical Resource**
4. **Grammatical Range & Accuracy**

### Chiqish formati
- Har bir mezon uchun ball + umumiy ball
- Xatolar ro‘yxati: `original -> corrected -> explanation`
- So‘zlarni kuchaytirish tavsiyalari (`B1 so‘z -> C1/Band 7+ ekvivalenti`)
- Namuna (Model Answer) bilan taqqoslash

---

## 5. Vocabulary & SRS Moduli

### Maqsad
Yangi so‘zlarni shunchaki yodlatish emas, balki kontekstda o‘rgatish va uzoq muddatli xotirada saqlash.

### Funksiyalar
- **Smart Word Card**:
  - So‘z va transkripsiya (IPA) + audio talaffuz (TTS)
  - O‘zbekcha va inglizcha izoh
  - Darajaga mos 2–3 ta kontekstual misol
  - Kollokatsiyalar (so‘z birikmalari) va sinonim/antonimlar
- **Spaced Repetition System (SRS)**:
  - SM-2 yoki FSRS algoritmi asosida takrorlash intervallari (`1 kun -> 3 kun -> 7 kun -> 14 kun ...`)
- **Mashq turlari**:
  - Flashcard (eslash)
  - Gap ichida bo‘sh joyni to‘ldirish (Fill in the blank)
  - Kontekstual tarjima va AI bilan gap tuzish (user so‘zdan foydalanib gap yozadi, AI tekshiradi)
