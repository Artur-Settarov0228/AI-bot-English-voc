import uuid
from typing import Optional
from sqlalchemy import BigInteger, Boolean, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db.base import Base, TimestampMixin, generate_uuid


class User(Base, TimestampMixin):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    telegram_id: Mapped[int] = mapped_column(
        BigInteger, unique=True, index=True, nullable=False
    )
    username: Mapped[Optional[str]] = mapped_column(String(64), nullable=True)
    first_name: Mapped[Optional[str]] = mapped_column(String(128), nullable=True)
    ui_language: Mapped[str] = mapped_column(String(10), default="uz", nullable=False)
    role: Mapped[str] = mapped_column(String(20), default="user", nullable=False)
    is_blocked: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    profile: Mapped[Optional["UserProfile"]] = relationship(
        "UserProfile", back_populates="user", uselist=False, cascade="all, delete-orphan"
    )


class UserProfile(Base, TimestampMixin):
    __tablename__ = "user_profiles"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=generate_uuid
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    track: Mapped[str] = mapped_column(String(20), default="cefr", nullable=False)  # ielts / cefr
    current_level: Mapped[str] = mapped_column(String(20), default="B1", nullable=False)  # A1..C2 / 4.0..9.0
    target_level: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    daily_goal_minutes: Mapped[int] = mapped_column(Integer, default=15, nullable=False)
    reminder_time: Mapped[Optional[str]] = mapped_column(String(10), default="20:00", nullable=True)
    streak_days: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="profile")
