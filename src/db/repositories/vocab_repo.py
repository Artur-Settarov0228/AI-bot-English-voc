from datetime import datetime, timezone
from typing import Optional, Sequence
import uuid
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from src.db.models.vocabulary import UserVocabulary, VocabItem


class VocabRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_or_create_vocab_item(
        self,
        lemma: str,
        part_of_speech: str,
        meaning_uz: str,
        ipa: Optional[str] = None,
        definition_en: Optional[str] = None,
        examples: Optional[list[dict]] = None,
        collocations: Optional[list[str]] = None,
    ) -> VocabItem:
        stmt = select(VocabItem).where(
            func.lower(VocabItem.lemma) == lemma.lower().strip(),
            VocabItem.part_of_speech == part_of_speech.lower().strip(),
        )
        result = await self.session.execute(stmt)
        item = result.scalar_one_or_none()

        if not item:
            item = VocabItem(
                lemma=lemma.lower().strip(),
                part_of_speech=part_of_speech.lower().strip(),
                meaning_uz=meaning_uz,
                ipa=ipa,
                definition_en=definition_en,
                examples_json=examples,
                collocations_json=collocations,
            )
            self.session.add(item)
            await self.session.flush()

        return item

    async def add_to_user_vocab(
        self,
        user_id: uuid.UUID,
        vocab_item_id: uuid.UUID,
        source_module: str = "manual",
    ) -> UserVocabulary:
        stmt = select(UserVocabulary).where(
            UserVocabulary.user_id == user_id,
            UserVocabulary.vocab_item_id == vocab_item_id,
        )
        result = await self.session.execute(stmt)
        uv = result.scalar_one_or_none()

        if not uv:
            now = datetime.now(timezone.utc)
            uv = UserVocabulary(
                user_id=user_id,
                vocab_item_id=vocab_item_id,
                source_module=source_module,
                ease_factor=2.5,
                interval_days=1,
                repetitions=0,
                lapses=0,
                next_review_at=now,
            )
            self.session.add(uv)
            await self.session.flush()

        return uv

    async def get_user_vocab_by_id(
        self,
        user_vocab_id: uuid.UUID,
    ) -> Optional[UserVocabulary]:
        stmt = (
            select(UserVocabulary)
            .where(UserVocabulary.id == user_vocab_id)
            .options(selectinload(UserVocabulary.vocab_item))
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def get_due_cards_for_user(
        self,
        user_id: uuid.UUID,
        limit: int = 15,
    ) -> Sequence[UserVocabulary]:
        now = datetime.now(timezone.utc)
        stmt = (
            select(UserVocabulary)
            .where(
                UserVocabulary.user_id == user_id,
                UserVocabulary.next_review_at <= now,
            )
            .options(selectinload(UserVocabulary.vocab_item))
            .order_by(UserVocabulary.next_review_at.asc())
            .limit(limit)
        )
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def update_srs_status(
        self,
        user_vocab_id: uuid.UUID,
        ease_factor: float,
        interval_days: int,
        repetitions: int,
        lapses: int,
        next_review_at: datetime,
    ) -> None:
        stmt = select(UserVocabulary).where(UserVocabulary.id == user_vocab_id)
        result = await self.session.execute(stmt)
        uv = result.scalar_one_or_none()
        if uv:
            uv.ease_factor = ease_factor
            uv.interval_days = interval_days
            uv.repetitions = repetitions
            uv.lapses = lapses
            uv.next_review_at = next_review_at
            uv.last_reviewed_at = datetime.now(timezone.utc)
            await self.session.flush()
