from typing import Any, Optional
from pydantic import BaseModel, ConfigDict, Field


class KeyVocabularyItem(BaseModel):
    lemma: str
    part_of_speech: str = "noun"
    ipa: Optional[str] = None
    meaning_uz: str
    example: str


class ReadingQuestion(BaseModel):
    id: str
    type: str  # true_false_not_given, multiple_choice, gap_fill, matching_headings
    prompt: str
    options: Optional[list[str]] = None
    correct_answer: str
    evidence_quote: str
    explanation_uz: str


class ReadingParagraph(BaseModel):
    label: str  # A, B, C...
    text: str


class ReadingExerciseDTO(BaseModel):
    track: str
    level: str
    title: str
    paragraphs: list[ReadingParagraph]
    questions: list[ReadingQuestion]
    key_vocabulary: list[KeyVocabularyItem]


class WritingCorrection(BaseModel):
    original: str
    corrected: str
    error_type: str
    explanation_uz: str


class VocabUpgrade(BaseModel):
    basic: str
    upgraded: str
    meaning_uz: str


class WritingScoreBreakdown(BaseModel):
    task_response: float
    coherence_cohesion: float
    lexical_resource: float
    grammatical_range_accuracy: float
    overall_band: float


class WritingEvaluationDTO(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    word_count: int
    scores: WritingScoreBreakdown
    strengths_uz: str
    corrections: list[WritingCorrection]
    vocab_upgrades: list[VocabUpgrade]
    model_answer: str


class SpeakingScoreBreakdown(BaseModel):
    fluency_cohesion: float
    lexical_resource: float
    grammar: float
    pronunciation: float
    overall_band: float


class PronunciationNote(BaseModel):
    word: str
    tip_uz: str


class SpeakingEvaluationDTO(BaseModel):
    transcript: str
    duration_sec: int
    scores: SpeakingScoreBreakdown
    better_version: str
    pronunciation_notes: list[PronunciationNote]
    follow_up_question: str
