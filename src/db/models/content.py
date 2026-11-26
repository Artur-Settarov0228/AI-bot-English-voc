import uuid
from typing import Any, Optional
from sqlalchemy import BigInteger, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.base import Base, TimestampMixin, generate_uuid


class LearningContent(Base, TimestampMixin):
    __tablename__ = "learning_contents"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    module: Mapped[str] = mapped_column(String(32), nullable=False)  # reading, listening, writing, speaking
    track: Mapped[str] = mapped_column(String(20), nullable=False)  # cefr, ielts
    level: Mapped[str] = mapped_column(String(20), nullable=False)
    topic: Mapped[str] = mapped_column(String(128), nullable=False)
    content_hash: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    payload_json: Mapped[dict[str, Any]] = mapped_column(JSONB, nullable=False)
    audio_url: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)


class LearningSession(Base, TimestampMixin):
    __tablename__ = "learning_sessions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    module: Mapped[str] = mapped_column(String(32), nullable=False)
    content_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("learning_contents.id", ondelete="SET NULL"), nullable=True
    )
    status: Mapped[str] = mapped_column(String(20), default="active", nullable=False)  # active, completed, abandoned


class Attempt(Base, TimestampMixin):
    __tablename__ = "attempts"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    session_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True), ForeignKey("learning_sessions.id", ondelete="CASCADE"), nullable=True
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), index=True, nullable=False
    )
    module: Mapped[str] = mapped_column(String(32), nullable=False)
    user_input_text: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    audio_file_ref: Mapped[Optional[str]] = mapped_column(String(256), nullable=True)
    ai_feedback_json: Mapped[Optional[dict[str, Any]]] = mapped_column(JSONB, nullable=True)
    score_numeric: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    band_or_cefr: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    tokens_used: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
