# 14 — API and Data Contracts

Ushbu hujjat tizim ichidagi asosiy Pydantic / JSON shartnomalarini belgilaydi. Barcha AI va servis javoblari shu kontraktlarga mos bo‘lishi shart.

---

## 1. Reading Exercise Contract (`ReadingExerciseDTO`)

```json
{
  "track": "ielts",
  "level": "Band 6.5",
  "title": "Urban Vertical Farming",
  "paragraphs": [
    {"label": "A", "text": "..."}
  ],
  "questions": [
    {
      "id": "q1",
      "type": "true_false_not_given",
      "prompt": "Vertical farms require less water than traditional agriculture.",
      "options": ["TRUE", "FALSE", "NOT GIVEN"],
      "correct_answer": "TRUE",
      "evidence_quote": "Vertical systems use up to 95 percent less water...",
      "explanation_uz": "A paragrafda vertikal tizimlar 95% gacha kamroq suv ishlatishi aytilgan."
    }
  ],
  "key_vocabulary": [
    {
      "lemma": "sustainable",
      "part_of_speech": "adjective",
      "ipa": "/səˈsteɪnəbl/",
      "meaning_uz": "barqaror, uzoq muddat davom eta oladigan",
      "example": "Sustainable agriculture protects future generations."
    }
  ]
}
```

---

## 2. Writing Evaluation Contract (`WritingEvaluationDTO`)

```json
{
  "word_count": 268,
  "scores": {
    "task_response": 6.5,
    "coherence_cohesion": 6.5,
    "lexical_resource": 6.0,
    "grammatical_range_accuracy": 6.0,
    "overall_band": 6.5
  },
  "strengths_uz": "Mavzu to‘liq ochilgan va paragraflar mantiqiy ajratilgan.",
  "corrections": [
    {
      "original": "Many peoples thinks technology is bad.",
      "corrected": "Many people think that technology has drawbacks.",
      "error_type": "subject_verb_agreement",
      "explanation_uz": "'People' ko‘plikdagi ot bo‘lgani uchun 'peoples' emas va fe'lga '-s' qo‘shilmaydi."
    }
  ],
  "vocab_upgrades": [
    {"basic": "very big problem", "upgraded": "pressing challenge", "meaning_uz": "dolzarb muammo"}
  ],
  "model_answer": "..."
}
```

---

## 3. Speaking Evaluation Contract (`SpeakingEvaluationDTO`)

```json
{
  "transcript": "...",
  "duration_sec": 54,
  "scores": {
    "fluency_cohesion": 6.5,
    "lexical_resource": 6.0,
    "grammar": 6.0,
    "pronunciation": 6.5,
    "overall_band": 6.5
  },
  "better_version": "...",
  "pronunciation_notes": [
    {"word": "comfortable", "tip_uz": "'komf-tə-bəl' tarzida 3 bo‘g‘inda talaffuz qilinadi."}
  ],
  "follow_up_question": "How has this changed in your country over the last decade?"
}
```

---

## 4. Listening Task Contract (`ListeningTaskDTO`)

```json
{
  "part": "ielts_part_1",
  "level": "B2",
  "title": "Library Membership Registration",
  "segments": [
    {"speaker_id": "librarian", "voice": "uk_female", "text": "Good morning, how can I help?", "pause_ms": 400},
    {"speaker_id": "student", "voice": "us_male", "text": "Hi, I'd like to sign up for a card.", "pause_ms": 500}
  ],
  "questions": [
    {
      "id": "q1",
      "type": "form_completion",
      "prompt": "Applicant's surname: ______",
      "correct_answer": "Henderson",
      "explanation_uz": "Talaba familiyasini H-E-N-D-E-R-S-O-N deb harflab aytadi."
    }
  ]
}
```
