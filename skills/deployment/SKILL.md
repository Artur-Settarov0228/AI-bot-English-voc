---
name: deployment
description: >-
  Use this skill when configuring Docker, docker-compose, CI/CD pipelines,
  environment variables, Alembic startup migrations, healthchecks, or monitoring
  for staging and production.
---

# Deployment Skill

Loyihani Docker, CI/CD va production muhitiga chiqarish hamda monitoringni sozlash skilli.

## Asosiy Manba
- `docs/11_DEPLOYMENT_GUIDE.md`

## Qadamlar

1. **Konteynerizatsiya**:
   - Multi-stage `Dockerfile` (non-root user bilan) va `docker-compose.yml` (`bot`, `worker`, `postgres`, `redis`).
2. **Konfiguratsiya**:
   - `.env.example` barcha kerakli o‘zgaruvchilarni hujjatlashtirishi kerak; default secretlar bo‘lmasin.
3. **Deploy Pipeline**:
   - Lint & Tests -> Build -> `alembic upgrade head` -> Zero-downtime restart -> `/health` & Telegram `getWebhookInfo` tekshiruvi.
4. **Observability & Backup**:
   - Sentry DSN, strukturalangan JSON loglar va kunlik PostgreSQL backup skriptini sozlang.

## Tekshiruv (Validation)

- `docker compose config` va konteynerlarning healthcheck statusini (`healthy`) tekshiring.
