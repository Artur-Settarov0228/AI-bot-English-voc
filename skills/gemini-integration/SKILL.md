---
name: gemini-integration
description: >-
  Use this skill when integrating or debugging Google Gemini API calls, structured
  JSON outputs, multimodal audio/STT, TTS generation, prompt templates, or token
  usage tracking.
---

# Gemini Integration Skill

Google Gemini API bilan ishlash, structured JSON chiqishlar, audio STT/TTS va xarajat nazoratini amalga oshirish skilli.

## Asosiy Manbalar
- `docs/04_AI_ARCHITECTURE.md`
- `docs/14_API_AND_DATA_CONTRACTS.md`

## Qadamlar

1. **Yagona Gateway**:
   - Barcha chaqiruvlarni `ai/gemini_client.py` orqali o‘tkazing; to‘g‘ridan-to‘g‘ri SDK chaqiruvlarini modullarga sochmang.
2. **Model Tanlash**:
   - Tezkor generatsiya (Reading/Vocab/Chat) -> `GEMINI_MODEL_FAST`.
   - Chuqur baholash (Writing/Speaking) -> `GEMINI_MODEL_PRO`.
3. **Structured Output & Validation**:
   - Har bir so‘rovda Pydantic schema (`response_schema`) bering va qaytgan JSON ni qayta validate qiling.
4. **Barqarorlik va Kesh**:
   - Transient xatolarda retry/backoff qo‘llang.
   - `input_tokens`, `output_tokens` va `latency_ms` ni telemetry/DB ga yozing.
5. **Prompt Injection Himoyasi**:
   - Foydalanuvchi matnini `<student_submission>` teglari bilan ajrating.

## Tekshiruv (Validation)

- Mocked Gemini javoblari bilan schema validatsiya va retry mexanizmi testlarini o‘tkazing.
