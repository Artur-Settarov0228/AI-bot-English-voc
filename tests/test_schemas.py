import pytest
from src.ai.schemas import (
    ReadingExerciseDTO,
    ReadingParagraph,
    ReadingQuestion,
    KeyVocabularyItem,
    WritingEvaluationDTO,
    WritingScoreBreakdown,
    WritingCorrection,
    VocabUpgrade,
)


def test_reading_dto_validation():
    exercise = ReadingExerciseDTO(
        track="ielts",
        level="Band 6.5",
        title="Urban Agriculture",
        paragraphs=[
            ReadingParagraph(label="A", text="Urban farming is transforming cities.")
        ],
        questions=[
            ReadingQuestion(
                id="q1",
                type="true_false_not_given",
                prompt="Urban farming takes place in rural areas.",
                correct_answer="FALSE",
                evidence_quote="Urban farming is transforming cities.",
                explanation_uz="Matnda qishloqda emas, balki shaharlarda ekani aytilgan.",
            )
        ],
        key_vocabulary=[
            KeyVocabularyItem(
                lemma="transform",
                meaning_uz="o'zgartirmoq, tubdan yangilamoq",
                example="Technology transforms our daily lives.",
            )
        ],
    )
    assert exercise.title == "Urban Agriculture"
    assert len(exercise.questions) == 1
    assert exercise.questions[0].correct_answer == "FALSE"


def test_writing_dto_validation():
    eval_dto = WritingEvaluationDTO(
        word_count=260,
        scores=WritingScoreBreakdown(
            task_response=6.5,
            coherence_cohesion=6.0,
            lexical_resource=6.5,
            grammatical_range_accuracy=6.0,
            overall_band=6.5,
        ),
        strengths_uz="Fikrlar ketma-ketligi yaxshi va tushunarli.",
        corrections=[
            WritingCorrection(
                original="He go to school yesterday.",
                corrected="He went to school yesterday.",
                error_type="past_tense",
                explanation_uz="O'tgan zamonda 'went' ishlatiladi.",
            )
        ],
        vocab_upgrades=[
            VocabUpgrade(
                basic="big change",
                upgraded="profound transformation",
                meaning_uz="chuqur o'zgarish",
            )
        ],
        model_answer="Sample model essay text...",
    )
    assert eval_dto.scores.overall_band == 6.5
    assert len(eval_dto.corrections) == 1
