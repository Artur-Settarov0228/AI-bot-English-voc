# 03 — Database Design

Asosiy ma’lumotlar bazasi: **PostgreSQL**. Kesh va FSM holatlar uchun: **Redis**.

---

## 1. Asosiy Jadvallar (Core Entities)

```mermaid
erDiagram
    USERS ||--o{ USER_PROFILES : has
    USERS ||--o{ SUBSCRIPTIONS : has
    USERS ||--o{ LEARNING_SESSIONS : starts
    USERS ||--o{ USER_VOCABULARY : collects
    LEARNING_SESSIONS ||--o{ ATTEMPTS : contains
    LEARNING_CONTENTS ||--o{ LEARNING_SESSIONS : used_in
    VOCAB_ITEMS ||--o{ USER_VOCABULARY : referenced_by
    SUBSCRIPTIONS ||--o{ PAYMENTS : paid_via
```

### 1.1 `users` & `user_profiles`
- `users`: `id (UUID PK)`, `telegram_id (BIGINT UNIQUE)`, `username`, `first_name`, `ui_language`, `role (user/admin)`, `is_blocked`, `created_at`
- `user_profiles`: `user_id (FK)`, `track (ielts/cefr)`, `current_level (A1..C2 / 4.0..9.0)`, `target_level`, `daily_goal_minutes`, `reminder_time`, `timezone`, `streak_days`, `last_active_date`

### 1.2 `learning_contents` (Keshlanadigan mashqlar ombori)
- `id (UUID PK)`, `module (reading/listening/writing_prompt/speaking_prompt)`, `track`, `level`, `topic`, `content_hash (UNIQUE)`, `payload_json (JSONB)`, `audio_url`, `created_at`

### 1.3 `learning_sessions` & `attempts`
- `learning_sessions`: `id`, `user_id`, `module`, `content_id (nullable)`, `status (active/completed/abandoned)`, `started_at`, `completed_at`
- `attempts`: `id`, `session_id`, `user_id`, `module`, `user_input_text`, `audio_file_ref`, `ai_feedback_json (JSONB)`, `score_numeric`, `band_or_cefr`, `tokens_used`, `created_at`

### 1.4 `vocab_items` & `user_vocabulary` (SRS)
- `vocab_items`: `id`, `lemma`, `part_of_speech`, `ipa`, `meaning_uz`, `definition_en`, `examples_json (JSONB)`, `collocations_json (JSONB)`, `audio_url`, `UNIQUE(lemma, part_of_speech)`
- `user_vocabulary`: `id`, `user_id`, `vocab_item_id`, `source_module`, `ease_factor`, `interval_days`, `repetitions`, `lapses`, `next_review_at`, `last_reviewed_at`, `UNIQUE(user_id, vocab_item_id)`

### 1.5 `plans`, `subscriptions`, `payments`, `daily_usage`
- `plans`: `id`, `code (free/pro_monthly/pro_yearly)`, `price_amount`, `currency`, `limits_json (JSONB)`, `is_active`
- `subscriptions`: `id`, `user_id`, `plan_id`, `status (active/expired/canceled)`, `starts_at`, `ends_at`, `auto_renew`
- `payments`: `id`, `user_id`, `subscription_id`, `provider`, `external_tx_id (UNIQUE)`, `amount`, `currency`, `status (pending/paid/failed/refunded)`, `raw_payload (JSONB)`, `created_at`
- `daily_usage`: `id`, `user_id`, `usage_date`, `reading_count`, `listening_count`, `speaking_count`, `writing_count`, `ai_tokens_used`, `UNIQUE(user_id, usage_date)`

---

## 2. Indekslar va Migratsiya Qoidalari

- **Majburiy indekslar**:
  - `users(telegram_id)`
  - `user_vocabulary(user_id, next_review_at)` — kunlik SRS navbatini tezkor olish uchun
  - `attempts(user_id, module, created_at DESC)` — foydalanuvchi progressi uchun
  - `daily_usage(user_id, usage_date)` — kvota tekshiruvi uchun
- **Migratsiyalar**: barcha sxema o‘zgarishlari **Alembic** orqali versiyalanadi; qo‘lda `ALTER TABLE` qilish taqiqlanadi.
