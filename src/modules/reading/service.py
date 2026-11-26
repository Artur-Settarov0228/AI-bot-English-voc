from dataclasses import dataclass
from typing import Optional
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from src.ai.schemas import ReadingExerciseDTO, ReadingQuestion
from src.db.repositories.content_repo import ContentRepository
from src.modules.reading.engine import ReadingEngine


@dataclass
class AnswerCheckResult:
    is_correct: bool
    user_answer: str
    correct_answer: str
    evidence_quote: str
    explanation_uz: str


class ReadingService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.engine = ReadingEngine()
        self.content_repo = ContentRepository(session)

    async def get_or_create_exercise(
        self,
        track: str,
        level: str,
        topic: str = "Technology & Society",
    ) -> ReadingExerciseDTO:
        content_hash = self.engine.calculate_content_hash(track, level, topic)
        existing = await self.content_repo.get_by_hash(content_hash)

        if existing:
            return ReadingExerciseDTO.model_validate(existing.payload_json)

        exercise = await self.engine.generate_exercise(track, level, topic)

        await self.content_repo.save_content(
            module="reading",
            track=track,
            level=level,
            topic=topic,
            content_hash=content_hash,
            payload_json=exercise.model_dump(),
        )
        return exercise

    @staticmethod
    def check_answer(question: ReadingQuestion, user_answer: str) -> AnswerCheckResult:
        normalized_user = user_answer.strip().lower()
        normalized_correct = question.correct_answer.strip().lower()

        is_correct = normalized_user == normalized_correct

        return AnswerCheckResult(
            is_correct=is_correct,
            user_answer=user_answer,
            correct_answer=question.correct_answer,
            evidence_quote=question.evidence_quote,
            explanation_uz=question.explanation_uz,
        )

    async def finish_session(
        self,
        user_id: uuid.UUID,
        total_questions: int,
        correct_count: int,
    ) -> float:
        score_percent = round((correct_count / total_questions) * 100, 1) if total_questions > 0 else 0.0

        await self.content_repo.record_attempt(
            user_id=user_id,
            module="reading",
            score_numeric=score_percent,
            ai_feedback_json={
                "total_questions": total_questions,
                "correct_count": correct_count,
                "score_percent": score_percent,
            },
        )
        return score_percent
