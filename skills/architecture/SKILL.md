---
name: architecture
description: >-
  Use this skill when designing new modules, refactoring boundaries, defining
  interfaces/DTOs, or making system architecture decisions for the English AI
  Teacher project.
---

# Architecture Skill

Tizimning modulli arxitekturasini saqlash va qatlamlararo chegaralarni to‘g‘ri qurish skilli.

## Asosiy Manbalar
- `docs/02_SYSTEM_ARCHITECTURE.md`
- `docs/13_CODING_STANDARDS.md`
- `docs/14_API_AND_DATA_CONTRACTS.md`

## Qadamlar

1. **Qatlamlar chegarasini tekshirish**:
   - `bot/` (transport) -> `services/` (use cases) -> `ai/` & `db/repositories/` (infrastructure).
   - Pastki qatlamlar (masalan, `db/` yoki `ai/`) hech qachon `bot/` ni import qilmasligi kerak.
2. **DTO va Kontraktlar**:
   - Modullar orasida xom dict emas, Pydantic modellar / typed DTO lar ishlating.
3. **Kengaytiruvchanlik**:
   - Yangi to‘lov provayderi yoki AI modeli qo‘shilganda Protocol / Abstract interface orqali ulang.
4. **ADR yozish**:
   - Har bir muhim arxitektura qarorini `implementation/DECISIONS.md` da qayd eting.

## Tekshiruv (Validation)

- Sirkulyar importlar (`circular imports`) va transport qatlamida SQL/Gemini chaqiruvlari yo‘qligini tekshiring.
