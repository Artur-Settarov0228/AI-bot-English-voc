import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from src.ai.schemas import WritingEvaluationDTO
from src.db.repositories.content_repo import ContentRepository
from src.modules.writing.engine import WritingEngine


class WritingService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.engine = WritingEngine()
        self.content_repo = ContentRepository(session)

    async def evaluate_and_record(
        self,
        user_id: uuid.UUID,
        task_prompt: str,
        student_text: str,
        task_type: str = "ielts_task_2",
    ) -> WritingEvaluationDTO:
        eval_result = await self.engine.evaluate_submission(
            task_prompt=task_prompt,
            student_text=student_text,
            task_type=task_type,
        )

        # Foydalanuvchi urinishini bazaga yozish
        await self.content_repo.record_attempt(
            user_id=user_id,
            module="writing",
            user_input_text=student_text,
            ai_feedback_json=eval_result.model_dump(),
            score_numeric=eval_result.scores.overall_band,
            band_or_cefr=f"Band {eval_result.scores.overall_band}",
        )

        return eval_result
