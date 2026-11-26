# Architectural Decisions Record (DECISIONS.md)

## ADR-001: Modular Monolith Arxitekturasi
- **Sana**: 2026-11-26
- **Qaror**: MVP va o‘sish bosqichi uchun tizim Modular Monolith sifatida quriladi (`bot/`, `services/`, `modules/`, `ai/`, `db/`, `workers/`).
- **Sabab**: Rivojlantirish tezligi yuqori, deployment oddiy, shu bilan birga qatlamlar qat’iy ajratilgani uchun kelajakda workerlarni alohida servisga chiqarish oson.

## ADR-002: Google Gemini Asosiy AI Dvigateli Sifatida
- **Sana**: 2026-11-26
- **Qaror**: Matn generatsiyasi, structured JSON chiqishlar, multimodal audio tahlili va TTS uchun Gemini oilasi modellari (`FAST` va `PRO` sinflari) tanlandi.
- **Sabab**: Bitta ekotizimda ham arzon tezkor generatsiya, ham chuqur rubrikali baholash va audio bilan ishlash imkoniyati mavjud.

## ADR-003: PostgreSQL + Redis Saqlash Qatlami
- **Sana**: 2026-11-26
- **Qaror**: Asosiy ma’lumotlar (users, attempts, SRS vocab, payments) uchun PostgreSQL (`JSONB` bilan), FSM holatlar, rate-limit va kesh uchun Redis tanlandi.
- **Sabab**: ACID tranzaksiyalar (ayniqsa to‘lov va SRS uchun) va tezkor kesh/FSM boshqaruvi talab etiladi.

## ADR-004: Antigravity IDE Agent Skills Integratsiyasi
- **Sana**: 2026-11-26
- **Qaror**: Muhandislik skillari `skills/` papkasida joylashtirildi va `.agents/skills.json` orqali Antigravity ga ulandi.
- **Sabab**: Loyiha tuzilmasi toza saqlanadi va barcha AI agentlar skillarni avtomatik topadi.
