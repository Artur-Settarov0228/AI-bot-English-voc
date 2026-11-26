---
name: subscription-billing
description: >-
  Use this skill when implementing pricing plans, daily usage quotas, premium
  feature gating, payment checkout links/invoices, or payment provider webhooks.
---

# Subscription & Billing Skill

Tariflar, kunlik limitlar (quota) va to‘lov tizimini xavfsiz integratsiya qilish skilli.

## Asosiy Manbalar
- `docs/08_SUBSCRIPTION_AND_PAYMENT.md`
- `docs/09_SECURITY_REQUIREMENTS.md`

## Qadamlar

1. **Quota Gatekeeper**:
   - Har bir AI modulidan oldin `daily_usage` va faol `subscriptions` ni tekshiring.
   - Free limit tugaganda aniq va do‘stona `/premium` taklifini chiqaring.
2. **Payment Creation**:
   - To‘lov yaratishda narxni faqat serverdagi `plans` jadvalidan oling.
3. **Webhook & Idempotency**:
   - Provayder imzosini (`signature`) tekshiring.
   - `external_tx_id` bo‘yicha takroriy callbacklarni xavfsiz e’tiborsiz qoldiring.
   - Bitta DB tranzaksiyasida `payments.status = 'paid'` va `subscriptions` muddatini yangilang.

## Tekshiruv (Validation)

- Noto‘g‘ri imzo, soxta summa, va bir xil `external_tx_id` ikki marta kelishi holatlarini integratsiya testlari bilan tekshiring.
