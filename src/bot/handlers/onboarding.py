from aiogram import F, Router, types
from aiogram.fsm.context import FSMContext
from src.bot.keyboards.main import get_level_keyboard, get_main_menu_keyboard, get_track_keyboard
from src.bot.states.onboarding import OnboardingState
from src.bot.utils import esc
from src.db.repositories.user_repo import UserRepository
from src.db.session import async_session_factory

router = Router(name="onboarding_router")


@router.callback_query(OnboardingState.choosing_language, F.data.startswith("lang:"))
async def process_language(callback: types.CallbackQuery, state: FSMContext) -> None:
    lang = callback.data.split(":")[1]
    await state.update_data(ui_language=lang)

    await callback.message.edit_text(
        "🎯 <b>Qaysi yo'nalish bo'yicha tayyorlanmoqchisiz?</b>",
        reply_markup=get_track_keyboard(),
        parse_mode="HTML",
    )
    await state.set_state(OnboardingState.choosing_track)
    await callback.answer()


@router.callback_query(OnboardingState.choosing_track, F.data.startswith("track:"))
async def process_track(callback: types.CallbackQuery, state: FSMContext) -> None:
    track = callback.data.split(":")[1]
    await state.update_data(track=track)

    await callback.message.edit_text(
        "📊 <b>Joriy darajangizni tanlang:</b>\n"
        "(Agar aniq bilmasangiz, test topshirishingiz mumkin)",
        reply_markup=get_level_keyboard(track),
        parse_mode="HTML",
    )
    await state.set_state(OnboardingState.choosing_level)
    await callback.answer()


@router.callback_query(OnboardingState.choosing_level, F.data.startswith("lvl:"))
async def process_level(callback: types.CallbackQuery, state: FSMContext) -> None:
    lvl = callback.data.split(":")[1]
    data = await state.get_data()
    ui_language = data.get("ui_language", "uz")
    track = data.get("track", "cefr")
    saved_level = "B1" if lvl == "test" and track == "cefr" else ("Band 6.5" if lvl == "test" else lvl)
    if track == "ielts" and not saved_level.startswith("Band"):
        saved_level = f"Band {saved_level}"

    async with async_session_factory() as session:
        user_repo = UserRepository(session)
        user = await user_repo.get_by_telegram_id(callback.from_user.id)
        if not user:
            user = await user_repo.create_user(
                telegram_id=callback.from_user.id,
                username=callback.from_user.username,
                first_name=callback.from_user.first_name,
                ui_language=ui_language,
            )
        else:
            user.ui_language = ui_language
        await user_repo.update_profile(
            user_id=user.id,
            track=track,
            current_level=saved_level,
        )
        await session.commit()

    track_name = "IELTS" if track == "ielts" else "General English (CEFR)"

    await callback.message.delete()
    await callback.message.answer(
        f"✅ <b>Ajoyib! Sizning profilingiz saqlandi.</b>\n\n"
        f"• Yo'nalish: <b>{esc(track_name)}</b>\n"
        f"• Daraja: <b>{esc(saved_level)}</b>\n\n"
        f"O'rganishni boshlash uchun quyidagi menyudan bo'limni tanlang:",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )
    await state.clear()
    await callback.answer()
