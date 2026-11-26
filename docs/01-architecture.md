# Umumiy Tizim Arxitekturasi

Ushbu hujjat **AI-bot-English-voc** loyihasining texnologiya va platformadan (Telegram, Web, Mobile) mustaqil umumiy arxitekturasini belgilaydi.

---

## 1. Asosiy Qatlamlar (Core Layers)

```mermaid
flowchart TD
    U["Foydalanuvchi (Telegram / Web / Mobile)"] --> GW["Channel Adapter / Gateway"]
    GW --> ORCH["Session & Skill Orchestrator"]

    ORCH --> R["Reading Engine"]
    ORCH --> L["Listening Engine"]
    ORCH --> S["Speaking Engine"]
    ORCH --> W["Writing Engine"]
    ORCH --> V["Vocabulary & SRS Engine"]

    R --> AI["AI Gateway (LLM / TTS / STT)"]
    L --> AI
    S --> AI
    W --> AI
    V --> AI

    ORCH --> DB["Database (Users, Progress, Attempts, Vocab)"]
    L --> OBJ["Media Storage (Audio / Voice Files)"]
    S --> OBJ
```

### Qatlamlar vazifasi

1. **Channel Adapter / Gateway**
   - Tashqi interfeys bilan ishlaydi (masalan, Telegram Bot API, REST/WebSocket API).
   - Foydalanuvchi xabarlarini (matn, ovozli xabar, tugma bosish) yagona ichki formatga o‘tkazadi.
2. **Session & Skill Orchestrator**
   - Foydalanuvchining joriy holatini (`idle`, `in_reading`, `in_listening`, `in_speaking`, `in_writing`, `in_vocab_review`) boshqaradi.
   - Tanlangan yo‘nalish (**IELTS** yoki **CEFR A1–C2**) va darajaga mos modulni ishga tushiradi.
3. **Domain Engines (5 ta asosiy modul)**
   - Har bir modul o‘zining prompt shablonlari, strukturalangan JSON javob sxemalari va baholash qoidalariga ega.
4. **AI Gateway**
   - **LLM** — mashqlar yaratish, javoblarni tahlil qilish, tushuntirish va baholash.
   - **TTS (Text-to-Speech)** — Listening materiallari va so‘z talaffuzi uchun audio yaratish.
   - **STT (Speech-to-Text)** — Speaking javoblarini matnga o‘girish va talaffuz metrikalarini olish.
5. **Storage Layer**
   - **Database**: foydalanuvchi profili, daraja, mashq natijalari, lug‘at kartochkalari (SRS holati).
   - **Media Storage**: yaratilgan Listening audiolari va foydalanuvchi Speaking yozuvlari.

---

## 2. Foydalanuvchi Profili va Daraja Tizimi

Har bir foydalanuvchi uchun ikkita asosiy rejim qo‘llab-quvvatlanadi:

| Rejim | Daraja shkalasi | Asosiy maqsad |
| :--- | :--- | :--- |
| **General English** | `A1`, `A2`, `B1`, `B2`, `C1`, `C2` | Kundalik muloqot, grammatika, lug‘at va 4 ko‘nikma |
| **IELTS Preparation** | `Band 4.0` – `Band 9.0` | Academic / General Training formatidagi imtihon mashqlari |

---

## 3. Modullararo Integratsiya (Cross-Module Flow)

Loyihaning eng muhim ustunligi — barcha ko‘nikmalar **Vocabulary Engine** bilan bog‘langan:

- **Reading / Listening** mashqida foydalanuvchi bilmagan so‘zni tanlasa → kontekst tarjimasi + misol + SRS lug‘atiga saqlash.
- **Writing / Speaking** tekshiruvida AI yaxshiroq sinonim yoki C1/Band 7+ ibora taklif qilsa → bir bosishda lug‘atga qo‘shish.
- **Vocabulary Review** jarayonida foydalanuvchi takrorlayotgan so‘zlar keyingi Writing yoki Speaking topshiriqlarida maqsadli so‘z (target words) sifatida berilishi mumkin.

---

## 4. Tavsiya Etiladigan Texnologik Tamoyillar

- **Structured Outputs**: AI dan keladigan barcha mashqlar va baholash natijalari qat’iy JSON Schema orqali olinishi kerak (UI va DB barqarorligi uchun).
- **Prompt Versioning**: Har bir modulning system promptlari koddan ajratilgan holda versiyalanishi kerak.
- **Cost & Caching**: Bir xil daraja va mavzudagi Reading/Listening materiallarini va TTS audiolarini keshlash (cache) tavsiya etiladi.
- **Async Processing**: Audio generatsiya (TTS) va ovoz tahlili (STT + baholash) navbat (queue) yoki asinxron oqim orqali bajarilishi kerak.
