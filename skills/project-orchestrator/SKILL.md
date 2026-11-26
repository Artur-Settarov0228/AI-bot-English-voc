---
name: project-orchestrator
description: >-
  Use this skill when planning multi-module features, coordinating implementation
  phases, breaking down tasks in TASKS.md, or tracking project status and
  Definition of Done across the English AI Teacher repository.
---

# Project Orchestrator Skill

Loyihani bosqichma-bosqich rejalashtirish, vazifalarni taqsimlash va statusni yuritish uchun asosiy koordinator skill.

## Qadamlar

1. **Holatni tekshirish**:
   - `implementation/PROJECT_STATUS.md`, `implementation/TASKS.md` va `docs/12_DEVELOPMENT_ROADMAP.md` ni o‘qing.
2. **Vazifani bo‘lish**:
   - Har bir feature ni arxitektura qatlamlariga ajrating: DB/Migration -> Service/AI -> Telegram Handler -> Tests.
   - Har bir sub-vazifa uchun qaysi `skills/<nom>/SKILL.md` ishlatilishini belgilang.
3. **Kontraktlarni muvofiqlashtirish**:
   - Modullar o‘zgarishida `docs/14_API_AND_DATA_CONTRACTS.md` mosligini tekshiring.
4. **Yakunlash va Hisobot**:
   - `docs/15_DEFINITION_OF_DONE.md` dagi barcha bandlar bajarilgandan keyingina `TASKS.md`, `PROJECT_STATUS.md` va `CHANGELOG.md` ni yangilang.

## Tekshiruv (Validation)

- `TASKS.md` da har bir vazifa aniq status (`[ ]`, `[/]`, `[x]`) va bog‘langan hujjatga ega bo‘lishi kerak.
- Muhim texnik tanlovlar `implementation/DECISIONS.md` ga yozilganini tekshiring.
