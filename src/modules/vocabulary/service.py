from dataclasses import dataclass
from typing import Optional, Sequence
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from src.ai.schemas import KeyVocabularyItem
from src.db.models.vocabulary import UserVocabulary
from src.db.repositories.vocab_repo import VocabRepository
from src.modules.vocabulary.srs import SM2Algorithm


@dataclass
class ReviewResultDTO:
    user_vocab_id: uuid.UUID
    lemma: str
    rating: int
    new_interval_days: int
    next_review_at_str: str


class VocabularyService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.repo = VocabRepository(session)

    async def add_word(
        self,
        user_id: uuid.UUID,
        lemma: str,
        part_of_speech: str,
        meaning_uz: str,
        ipa: Optional[str] = None,
        definition_en: Optional[str] = None,
        example: Optional[str] = None,
        source_module: str = "manual",
    ) -> UserVocabulary:
        examples = [{"text": example}] if example else None
        item = await self.repo.get_or_create_vocab_item(
            lemma=lemma,
            part_of_speech=part_of_speech,
            meaning_uz=meaning_uz,
            ipa=ipa,
            definition_en=definition_en,
            examples=examples,
        )
        return await self.repo.add_to_user_vocab(
            user_id=user_id,
            vocab_item_id=item.id,
            source_module=source_module,
        )

    async def add_key_vocab_item(
        self,
        user_id: uuid.UUID,
        item: KeyVocabularyItem,
        source_module: str = "reading",
    ) -> UserVocabulary:
        return await self.add_word(
            user_id=user_id,
            lemma=item.lemma,
            part_of_speech=item.part_of_speech,
            meaning_uz=item.meaning_uz,
            ipa=item.ipa,
            example=item.example,
            source_module=source_module,
        )

    async def get_card_by_id(
        self,
        user_vocab_id: uuid.UUID,
    ) -> Optional[UserVocabulary]:
        return await self.repo.get_user_vocab_by_id(user_vocab_id)

    async def get_due_cards(
        self,
        user_id: uuid.UUID,
        limit: int = 10,
    ) -> Sequence[UserVocabulary]:
        return await self.repo.get_due_cards_for_user(user_id=user_id, limit=limit)

    async def submit_review(
        self,
        user_vocab_id: uuid.UUID,
        rating: int,  # 1: Again, 2: Hard, 3: Good, 4: Easy
        current_ease_factor: float,
        repetitions: int,
        interval_days: int,
        lapses: int,
    ) -> ReviewResultDTO:
        calc = SM2Algorithm.calculate(
            rating=rating,
            current_ease_factor=current_ease_factor,
            repetitions=repetitions,
            interval_days=interval_days,
            lapses=lapses,
        )

        await self.repo.update_srs_status(
            user_vocab_id=user_vocab_id,
            ease_factor=calc.ease_factor,
            interval_days=calc.interval_days,
            repetitions=calc.repetitions,
            lapses=calc.lapses,
            next_review_at=calc.next_review_at,
        )

        return ReviewResultDTO(
            user_vocab_id=user_vocab_id,
            lemma="",
            rating=rating,
            new_interval_days=calc.interval_days,
            next_review_at_str=calc.next_review_at.strftime("%Y-%m-%d %H:%M"),
        )
