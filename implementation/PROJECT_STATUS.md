# Project Status

- **Joriy bosqich**: Phase 3 — Writing va Speaking Modullari (Amalga oshirildi)
- **Umumiy holat**: 
  - **Writing Engine & Service**: Rasmiy IELTS 4 ta baholash mezoni (`Task Response`, `Coherence & Cohesion`, `Lexical Resource`, `Grammar Accuracy`), IELTS Band Score yaxlitlash algoritmi (`src/modules/writing/scoring.py`), jumla darajasidagi xatolar tuzatishi va C1 darajadagi so'z tavsiyalari yaratildi.
  - **Speaking Engine & Service**: Telegram voice audio tahlili, 4 ta mezon bo'yicha baholash, transkript, `better_version` (native-like variant), talaffuz bo'yicha o'zbekcha maslahatlar va interaktiv follow-up savol yaratildi.
  - **Telegram Bot Handlers**: `✍️ Writing` va `🎙 Speaking` to'liq FSM bilan ulandi.
  - **Unit Testlar**: IELTS Band yaxlitlash qoidasi bo'yicha testlar 100% muvaffaqiyatli o'tdi (`tests/test_writing_scoring.py`).
- **Keyingi bosqich**: Phase 4 — Listening moduli (multi-speaker audio va ssenariy generatsiyasi) va AI Teacher adaptiv rivojlantirish.

---

## Modullar Holati

| Modul | Hujjat | Kod | Test | Holat |
| :--- | :---: | :---: | :---: | :--- |
| Foundation & DB | ✅ | ✅ | ✅ | Tayyor |
| Telegram Bot & Onboarding | ✅ | ✅ | ✅ | Tayyor |
| Gemini Gateway | ✅ | ✅ | ✅ | Tayyor |
| Reading Module | ✅ | ✅ | ✅ | Tayyor (Interactive flow) |
| Vocabulary & SRS | ✅ | ✅ | ✅ | Tayyor (SM-2 Algorithm) |
| Writing Module | ✅ | ✅ | ✅ | Tayyor (4 criteria & diff) |
| Speaking Module | ✅ | ✅ | ✅ | Tayyor (Voice eval & tips) |
| Listening Module | ✅ | ⏳ | ⏳ | Keyingi bosqich |
| Subscription & Billing | ✅ | ⏳ | ⏳ | Rejalashtirilgan |
