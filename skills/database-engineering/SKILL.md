---
name: database-engineering
description: >-
  Use this skill when creating or modifying PostgreSQL schemas, SQLAlchemy
  models, Alembic migrations, repository queries, or Redis caching/FSM keys.
---

# Database Engineering Skill

PostgreSQL sxemalari, Alembic migratsiyalari, repositorylar va Redis kalitlarini loyihalash skilli.

## Asosiy Manba
- `docs/03_DATABASE_DESIGN.md`

## Qadamlar

1. **Model va Migratsiya**:
   - `db/models/` da async SQLAlchemy 2.0 (`Mapped`, `mapped_column`) dan foydalaning.
   - Har bir sxema o‘zgarishi uchun `alembic revision --autogenerate` yarating va uni qo‘lda ko‘rib chiqing.
2. **Indeks va Uniqueness**:
   - `users(telegram_id)`, `user_vocabulary(user_id, next_review_at)`, `daily_usage(user_id, usage_date)` va `payments(external_tx_id)` indekslari/unique cheklovlari saqlanishini ta’minlang.
3. **Repository Pattern**:
   - Barcha querylar `db/repositories/` ichida yoziladi; N+1 muammolaridan qochish uchun `selectinload`/`joinedload` ishlating.
4. **Transaction & Idempotency**:
   - To‘lov faollashtirish va balans/obuna yangilash yagona DB tranzaksiyasi ichida bajariladi.

## Tekshiruv (Validation)

- `alembic upgrade head` va `alembic downgrade -1` xatosiz ishlashini tekshiring.
- Repository testlarini real test DB (yoki izolyatsiyalangan tranzaksiya) ustida yugurtiring.
