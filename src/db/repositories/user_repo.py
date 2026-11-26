from typing import Optional
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload
from src.db.models.user import User, UserProfile


class UserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def get_by_telegram_id(self, telegram_id: int) -> Optional[User]:
        stmt = (
            select(User)
            .where(User.telegram_id == telegram_id)
            .options(selectinload(User.profile))
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def create_user(
        self,
        telegram_id: int,
        username: Optional[str] = None,
        first_name: Optional[str] = None,
        ui_language: str = "uz",
    ) -> User:
        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            ui_language=ui_language,
        )
        self.session.add(user)
        await self.session.flush()

        profile = UserProfile(
            user_id=user.id,
            track="cefr",
            current_level="B1",
            daily_goal_minutes=15,
        )
        self.session.add(profile)
        await self.session.flush()
        user.profile = profile
        return user

    async def update_profile(
        self,
        user_id: str,
        track: Optional[str] = None,
        current_level: Optional[str] = None,
        target_level: Optional[str] = None,
        daily_goal_minutes: Optional[int] = None,
    ) -> None:
        stmt = select(UserProfile).where(UserProfile.user_id == user_id)
        result = await self.session.execute(stmt)
        profile = result.scalar_one_or_none()
        if profile:
            if track:
                profile.track = track
            if current_level:
                profile.current_level = current_level
            if target_level:
                profile.target_level = target_level
            if daily_goal_minutes is not None:
                profile.daily_goal_minutes = daily_goal_minutes
            await self.session.flush()
