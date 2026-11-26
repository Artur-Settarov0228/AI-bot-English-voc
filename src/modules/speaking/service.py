from typing import Optional
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from src.ai.schemas import SpeakingEvaluationDTO
from src.db.repositories.content_repo import ContentRepository
from src.modules.speaking.engine import SpeakingEngine


class SpeakingService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.engine = SpeakingEngine()
        self.content_repo = ContentRepository(session)

    async def evaluate_and_record(
        self,
        user_id: uuid.UUID,
        question_prompt: str,
        transcript_text: str,
        audio_file_ref: str = "",
        duration_sec: int = 45,
        audio_bytes: Optional[bytes] = None,
        audio_mime_type: str = "audio/ogg",
    ) -> SpeakingEvaluationDTO:
        eval_result = await self.engine.evaluate_speech_transcript(
            question_prompt=question_prompt,
            transcript_text=transcript_text,
            duration_sec=duration_sec,
            audio_bytes=audio_bytes,
            audio_mime_type=audio_mime_type,
        )

        await self.content_repo.record_attempt(
            user_id=user_id,
            module="speaking",
            user_input_text=eval_result.transcript or transcript_text,
            audio_file_ref=audio_file_ref,
            ai_feedback_json=eval_result.model_dump(),
            score_numeric=eval_result.scores.overall_band,
            band_or_cefr=f"Band {eval_result.scores.overall_band}",
        )

        return eval_result
