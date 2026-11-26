# Changelog

## [0.4.0] - 2026-11-26
### Added
- **Phase 3: Writing va Speaking Modullari** to'liq amalga oshirildi:
  - Rasmiy IELTS Band Score yaxlitlash algoritmi (`src/modules/writing/scoring.py`).
  - Writing Engine va Service (`src/modules/writing/`): 4 mezon (`Task Response`, `Coherence & Cohesion`, `Lexical Resource`, `Grammar Accuracy`), grammatik xatolar tahlili (`original -> corrected -> izoh`), C1 darajadagi so'z tavsiyalari va Band 8.5+ Model Answer.
  - Speaking Engine va Service (`src/modules/speaking/`): ovozli nutq tahlili, 4 ta mezon, `better_version` (native-like variant), talaffuz bo'yicha maslahatlar va follow-up savollar.
  - Telegram bot handlerlari: `src/bot/handlers/writing.py` (insho qabul qilish va tahlil) hamda `src/bot/handlers/speaking.py` (ovozli xabarni qabul qilish va natijani chiqarish).
  - IELTS Band Score yaxlitlash qoidasi uchun unit testlar (`tests/test_writing_scoring.py`).

## [0.3.0] - 2026-11-26
### Added
- **Phase 2: Reading Moduli va Vocabulary SRS tizimi**:
  - SuperMemo-2 (SM-2) algoritmi, Reading Engine, Vocab va Content repolari, bot interaktiv mashqlari.

## [0.2.0] - 2026-11-26
### Added
- **Phase 1: Foundation & Core Bot**:
  - pyproject.toml, docker-compose.yml, async DB modellar, aiogram bot skeleti, Gemini gateway.

## [0.1.0] - 2026-11-26
### Added
- Loyiha hujjatlari (`docs/00`–`15`), 11 ta agent skillari va boshqaruv tizimi.
