# 15 — Definition of Done (DoD)

Har bir feature, bugfix yoki modul faqat quyidagi barcha shartlar bajarilganda **Done (Tayyor)** deb hisoblanadi:

---

## 1. Kod va Arxitektura
- [ ] Kod [13_CODING_STANDARDS.md](./13_CODING_STANDARDS.md) va `AGENTS.md` qatlamlariga mos yozilgan.
- [ ] Yangi ma’lumotlar bazasi o‘zgarishi uchun Alembic migratsiyasi yaratilgan va `upgrade`/`downgrade` tekshirilgan.
- [ ] DTO va AI JSON sxemalari [14_API_AND_DATA_CONTRACTS.md](./14_API_AND_DATA_CONTRACTS.md) ga mos va validatsiya qilinadi.

## 2. Xavfsizlik va Sifat
- [ ] Hech qanday maxfiy kalit, token yoki shaxsiy ma’lumot kodga yoki loglarga yozilmagan ([09_SECURITY_REQUIREMENTS.md](./09_SECURITY_REQUIREMENTS.md)).
- [ ] `ruff check`, `ruff format --check` va `mypy` xatosiz o‘tgan.

## 3. Testlar
- [ ] Yangi biznes-logika uchun unit testlar yozilgan.
- [ ] DB / Webhook / Bot oqimi uchun tegishli integratsiya yoki E2E testlar yozilgan va **barchasi yashil**.

## 4. Hujjatlashtirish va Tracking
- [ ] Agar shartnoma yoki arxitektura o‘zgargan bo‘lsa, `docs/` va `implementation/DECISIONS.md` yangilangan.
- [ ] `implementation/TASKS.md`, `implementation/PROJECT_STATUS.md` va `implementation/CHANGELOG.md` yangilangan.
