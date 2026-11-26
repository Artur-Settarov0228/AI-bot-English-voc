---
name: security-review
description: >-
  Use this skill when auditing code for security vulnerabilities, secret leaks,
  webhook authentication, rate limiting, prompt injection defense, or user data
  privacy compliance.
---

# Security Review Skill

Loyihada xavfsizlik talablari bajarilishini tekshirish va zaifliklarni aniqlash skilli.

## Asosiy Manba
- `docs/09_SECURITY_REQUIREMENTS.md`

## Tekshiruv Ro‘yxati (Audit Checklist)

1. **Secrets**: Kodda yoki git tarixida API kalitlar, bot tokenlar yoki DB parollar yo‘qligini tekshiring.
2. **Webhooks**: Telegram (`X-Telegram-Bot-Api-Secret-Token`) va to‘lov webhooklarida imzo tekshiruvi majburiyligini tasdiqlang.
3. **Abuse & Rate Limits**: Audio fayl hajmi/davomiyligi yuklashdan oldin cheklanganini va Redis rate-limit ishlashini tekshiring.
4. **Prompt Injection**: Foydalanuvchi matnlari `<student_submission>` tegida ajratilganini va AI javobi qat’iy schema orqali parse qilinishini tekshiring.
5. **Privacy & Logging**: Loglarda token va PII ma’lumotlar yashirilganini tasdiqlang.

## Tekshiruv (Validation)

- Topilgan har bir muammoni darajasi (`Critical / High / Medium / Low`), aniq fayl va tuzatish tavsiyasi bilan hisobot qiling.
