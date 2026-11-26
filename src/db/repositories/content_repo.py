from typing import Any, Optional
import uuid
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.db.models.content import Attempt, LearningContent, LearningSession


class ContentRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_hash(self, content_hash: str) -> Optional[LearningContent]:
        stmt = select(LearningContent).where(LearningContent.content_hash == content_hash)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def save_content(
        self,
        module: str,
        track: str,
        level: str,
        topic: str,
        content_hash: str,
        payload_json: dict[str, Any],
        audio_url: Optional[str] = None,
    ) -> LearningContent:
        content = LearningContent(
            module=module,
            track=track,
            level=level,
            topic=topic,
            content_hash=content_hash,
            payload_json=payload_json,
            audio_url=audio_url,
        )
        self.session.add(content)
        await self.session.flush()
        return content

    async def record_attempt(
        self,
        user_id: uuid.UUID,
        module: str,
        user_input_text: Optional[str] = None,
        ai_feedback_json: Optional[dict[str, Any]] = None,
        score_numeric: Optional[float] = None,
        band_or_cefr: Optional[str] = None,
        tokens_used: int = 0,
    ) -> Attempt:
        attempt = Attempt(
            user_id=user_id,
            module=module,
            user_input_text=user_input_text,
            ai_feedback_json=ai_feedback_json,
            score_numeric=score_numeric,
            band_or_cefr=band_or_cefr,
            tokens_used=tokens_used,
        )
        self.session.add(attempt)
        await self.session.flush()
        return attempt
