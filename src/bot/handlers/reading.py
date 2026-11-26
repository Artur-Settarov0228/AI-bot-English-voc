from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from src.ai.schemas import ReadingExerciseDTO, ReadingQuestion
from src.bot.keyboards.main import (
    MAIN_MENU_BUTTONS,
    MENU_READING,
    get_main_menu_keyboard,
)
from src.bot.states.learning import ReadingSessionState
from src.bot.utils import esc, split_message
from src.db.repositories.user_repo import UserRepository
from src.db.session import async_session_factory
from src.modules.reading.service import ReadingService

router = Router(name="reading_router")


def get_options_keyboard(question: ReadingQuestion, q_index: int) -> InlineKeyboardMarkup | None:
    if not question.options:
        return None
    buttons = [
        [
            InlineKeyboardButton(
                text=opt,
                callback_data=f"read_ans:{q_index}:{opt_idx}",
            )
        ]
        for opt_idx, opt in enumerate(question.options)
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)


@router.message(Command("reading"))
@router.message(F.text == MENU_READING)
async def start_reading_flow(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    wait_msg = await message.answer(
        "⏳ <b>Reading matni tayyorlanmoqda...</b>",
        parse_mode="HTML",
    )

    track = "ielts"
    level = "Band 6.5"
    async with async_session_factory() as session:
        user_repo = UserRepository(session)
        user = await user_repo.get_by_telegram_id(message.from_user.id)
        if not user:
            user = await user_repo.create_user(
                telegram_id=message.from_user.id,
                username=message.from_user.username,
                first_name=message.from_user.first_name,
            )
        if user.profile:
            track = user.profile.track
            level = user.profile.current_level

        service = ReadingService(session)
        exercise = await service.get_or_create_exercise(track=track, level=level)
        await session.commit()

    await wait_msg.delete()

    await state.update_data(
        exercise=exercise.model_dump(),
        current_q_idx=0,
        correct_count=0,
        total_questions=len(exercise.questions),
    )

    passage_text = (
        f"📖 <b>{esc(exercise.title)}</b> ({esc(exercise.track.upper())} - {esc(exercise.level)})\n\n"
    )
    for p in exercise.paragraphs:
        passage_text += f"<b>[{esc(p.label)}]</b> {esc(p.text)}\n\n"

    for chunk in split_message(passage_text):
        await message.answer(chunk, parse_mode="HTML")

    await send_next_question(message, state, message.from_user.id)


async def send_next_question(
    message: types.Message,
    state: FSMContext,
    telegram_user_id: int,
) -> None:
    data = await state.get_data()
    exercise = ReadingExerciseDTO.model_validate(data["exercise"])
    q_idx = data["current_q_idx"]

    if q_idx >= len(exercise.questions):
        correct = data["correct_count"]
        total = data["total_questions"]
        percent = round((correct / total) * 100, 1) if total > 0 else 0.0

        async with async_session_factory() as session:
            user_repo = UserRepository(session)
            user = await user_repo.get_by_telegram_id(telegram_user_id)
            if user:
                service = ReadingService(session)
                await service.finish_session(user.id, total, correct)
                await session.commit()

        summary = (
            f"🎉 <b>Reading mashqi yakunlandi!</b>\n\n"
            f"• To'g'ri javoblar: <b>{correct} / {total}</b>\n"
            f"• Natija: <b>{percent}%</b>\n\n"
            f"<b>Matndan ajratilgan muhim so'zlar:</b>\n"
        )
        for w in exercise.key_vocabulary:
            summary += f"• <b>{esc(w.lemma)}</b> ({esc(w.part_of_speech)}) — {esc(w.meaning_uz)}\n"

        await message.answer(
            summary,
            reply_markup=get_main_menu_keyboard(),
            parse_mode="HTML",
        )
        await state.clear()
        return

    q = exercise.questions[q_idx]
    kb = get_options_keyboard(q, q_idx)
    hint = "" if kb else "\n\n✍️ <i>Javobingizni matn shaklida yozib yuboring (chiqish uchun /cancel).</i>"
    q_text = (
        f"❓ <b>Savol {q_idx + 1}/{len(exercise.questions)}</b> ({esc(q.type)})\n\n"
        f"{esc(q.prompt)}{hint}"
    )

    await state.set_state(ReadingSessionState.answering_question)
    await message.answer(
        q_text,
        reply_markup=kb,
        parse_mode="HTML",
    )


def _format_answer_feedback(q: ReadingQuestion, is_correct: bool) -> str:
    if is_correct:
        header = "✅ <b>To'g'ri javob!</b>\n\n"
    else:
        header = f"❌ <b>Noto'g'ri.</b>\nTo'g'ri javob: <b>{esc(q.correct_answer)}</b>\n\n"
    return (
        f"{header}"
        f"📌 <b>Matndan asos:</b>\n<i>{esc(q.evidence_quote)}</i>\n\n"
        f"💡 <b>Izoh:</b>\n{esc(q.explanation_uz)}"
    )


@router.callback_query(ReadingSessionState.answering_question, F.data.startswith("read_ans:"))
async def handle_reading_answer(callback: types.CallbackQuery, state: FSMContext) -> None:
    parts = callback.data.split(":")
    q_index = int(parts[1])
    opt_idx = int(parts[2])

    data = await state.get_data()
    exercise = ReadingExerciseDTO.model_validate(data["exercise"])
    q = exercise.questions[q_index]

    selected_option = q.options[opt_idx] if q.options and opt_idx < len(q.options) else ""
    check = ReadingService.check_answer(q, selected_option)

    if check.is_correct:
        await state.update_data(correct_count=data["correct_count"] + 1)

    feedback = _format_answer_feedback(q, check.is_correct)
    await callback.message.edit_text(feedback, parse_mode="HTML")

    await state.update_data(current_q_idx=q_index + 1)
    await send_next_question(callback.message, state, callback.from_user.id)
    await callback.answer()


@router.message(
    ReadingSessionState.answering_question,
    F.text,
    ~F.text.startswith("/"),
    ~F.text.in_(MAIN_MENU_BUTTONS),
)
async def handle_reading_text_answer(message: types.Message, state: FSMContext) -> None:
    data = await state.get_data()
    exercise = ReadingExerciseDTO.model_validate(data["exercise"])
    q_idx = data["current_q_idx"]
    q = exercise.questions[q_idx]

    if q.options:
        await message.answer(
            "👆 Iltimos, yuqoridagi tugmalardan birini tanlang (chiqish uchun /cancel)."
        )
        return

    check = ReadingService.check_answer(q, message.text)
    if check.is_correct:
        await state.update_data(correct_count=data["correct_count"] + 1)

    await message.answer(_format_answer_feedback(q, check.is_correct), parse_mode="HTML")
    await state.update_data(current_q_idx=q_idx + 1)
    await send_next_question(message, state, message.from_user.id)
