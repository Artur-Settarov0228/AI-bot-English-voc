import uuid
from datetime import datetime
from typing import Any, Optional
from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.base import Base, TimestampMixin, generate_uuid


class VocabItem(Base, TimestampMixin):
    __tablename__ = "vocab_items"
    __table_args__ = (
        UniqueConstraint("lemma", "part_of_speech", name="uq_vocab_lemma_pos"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    lemma: Mapped[str] = mapped_column(String(128), index=True, nullable=False)
    part_of_speech: Mapped[str] = mapped_column(String(32), default="noun", nullable=False)
    ipa: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    meaning_uz: Mapped[str] = mapped_column(String, nullable=False)
    definition_en: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    examples_json: Mapped[Optional[list[dict[str, Any]]]] = mapped_column(JSONB, nullable=True)
    collocations_json: Mapped[Optional[list[str]]] = mapped_column(JSONB, nullable=True)
    audio_url: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)


class UserVocabulary(Base, TimestampMixin):
    __tablename__ = "user_vocabulary"
    __table_args__ = (
        UniqueConstraint("user_id", "vocab_item_id", name="uq_user_vocab_item"),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    vocab_item_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("vocab_items.id", ondelete="CASCADE"), nullable=False
    )
    source_module: Mapped[str] = mapped_column(String(32), default="manual", nullable=False)
    ease_factor: Mapped[float] = mapped_column(Float, default=2.5, nullable=False)
    interval_days: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    repetitions: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    lapses: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    next_review_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), index=True, nullable=False
    )
    last_reviewed_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)

    vocab_item: Mapped["VocabItem"] = relationship("VocabItem")
