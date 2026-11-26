from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from sqlalchemy import func, select
from src.bot.keyboards.main import (
    MENU_LISTENING,
    MENU_PREMIUM,
    MENU_PROGRESS,
    MENU_SETTINGS,
    get_language_keyboard,
    get_main_menu_keyboard,
)
from src.bot.states.onboarding import OnboardingState
from src.bot.utils import esc
from src.db.models.content import Attempt
from src.db.models.vocabulary import UserVocabulary
from src.db.repositories.user_repo import UserRepository
from src.db.session import async_session_factory

router = Router(name="modules_router")


@router.message(Command("listening"))
@router.message(F.text == MENU_LISTENING)
async def handle_listening_menu(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "🎧 <b>Listening Moduli</b>\n\n"
        "Audio ssenariy va savollar moduli ishlab chiqilmoqda (Phase 4).\n"
        "Hozircha <b>📖 Reading</b>, <b>✍️ Writing</b>, <b>🎙 Speaking</b> va <b>🧠 Vocabulary (SRS)</b> bo'limlaridan foydalanishingiz mumkin.",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("progress"))
@router.message(F.text == MENU_PROGRESS)
async def handle_progress_menu(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    attempts_count = 0
    vocab_count = 0
    streak_days = 0
    track_label = "IELTS"
    level_label = "Band 6.5"

    async with async_session_factory() as session:
        user_repo = UserRepository(session)
        user = await user_repo.get_by_telegram_id(message.from_user.id)
        if user:
            if user.profile:
                streak_days = user.profile.streak_days
                track_label = "IELTS" if user.profile.track == "ielts" else "General English (CEFR)"
                level_label = user.profile.current_level
            attempts_count = (
                await session.scalar(
                    select(func.count(Attempt.id)).where(Attempt.user_id == user.id)
                )
                or 0
            )
            vocab_count = (
                await session.scalar(
                    select(func.count(UserVocabulary.id)).where(UserVocabulary.user_id == user.id)
                )
                or 0
            )

    await message.answer(
        f"📊 <b>Sizning Natijalaringiz:</b>\n\n"
        f"• Yo'nalish: <b>{esc(track_label)}</b> ({esc(level_label)})\n"
        f"• Bajarilgan mashqlar: <b>{attempts_count} ta</b>\n"
        f"• Lug'atdagi so'zlar: <b>{vocab_count} ta</b>\n"
        f"• Streak (uzluksiz kunlar): <b>{streak_days} kun</b>",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("premium"))
@router.message(F.text == MENU_PREMIUM)
async def handle_premium_menu(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "💎 <b>Pro Obuna Imkoniyatlari:</b>\n\n"
        "• Cheksiz Writing va Speaking chuqur tahlili\n"
        "• Audio transkriptlar va cheksiz SRS lug'at kartalari\n"
        "• Shaxsiy o'quv dasturi va adaptiv testlar\n\n"
        "<i>To'lov integratsiyasi tez orada ulanadi.</i>",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("settings"))
@router.message(F.text == MENU_SETTINGS)
async def handle_settings_menu(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(OnboardingState.choosing_language)
    await message.answer(
        "⚙️ <b>Sozlamalar</b>\n\n"
        "Til, yo'nalish (IELTS/CEFR) va darajangizni yangilash uchun avval tilni tanlang:",
        reply_markup=get_language_keyboard(),
        parse_mode="HTML",
    )


@router.message(F.text)
async def handle_fallback_text(message: types.Message) -> None:
    await message.answer(
        "👋 Salom! Mashqni boshlash uchun pastdagi menyudan bo'limni tanlang:\n"
        "• <b>📖 Reading</b> — matn va testlar\n"
        "• <b>✍️ Writing</b> — insho tekshirish\n"
        "• <b>🎙 Speaking</b> — ovozli nutq tahlili\n"
        "• <b>🧠 Vocabulary (SRS)</b> — so'z takrorlash",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )
