from io import BytesIO
from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from src.bot.keyboards.main import (
    MAIN_MENU_BUTTONS,
    MENU_SPEAKING,
    get_main_menu_keyboard,
)
from src.bot.states.writing_speaking import SpeakingSessionState
from src.bot.utils import esc, split_message
from src.db.repositories.user_repo import UserRepository
from src.db.session import async_session_factory
from src.modules.speaking.service import SpeakingService

router = Router(name="speaking_router")

MAX_VOICE_SECONDS = 180
MAX_VOICE_BYTES = 5 * 1024 * 1024

DEFAULT_SPEAKING_PROMPT = (
    "Describe a hobby or activity you enjoy doing in your free time. "
    "Why do you enjoy it, and how often do you do it?"
)


@router.message(Command("speaking"))
@router.message(F.text == MENU_SPEAKING)
async def start_speaking_flow(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    text = (
        "🎙 <b>Speaking Simulyatori (IELTS / CEFR)</b>\n\n"
        f"❓ <b>Savol:</b>\n<i>{esc(DEFAULT_SPEAKING_PROMPT)}</i>\n\n"
        "🎤 <b>Ko'rsatma:</b>\n"
        "Ushbu savolga ingliz tilida javob berib, <b>ovozli xabar (voice message)</b> yuboring (30-60 soniya).\n\n"
        "<i>Bekor qilish uchun /cancel yozing yoki menyudan boshqa bo'limni tanlang.</i>"
    )
    await state.set_state(SpeakingSessionState.waiting_for_voice)
    await state.update_data(prompt=DEFAULT_SPEAKING_PROMPT)
    await message.answer(text, reply_markup=get_main_menu_keyboard(), parse_mode="HTML")


@router.message(SpeakingSessionState.waiting_for_voice, F.voice)
async def process_speaking_voice(message: types.Message, state: FSMContext) -> None:
    voice = message.voice
    duration = voice.duration or 30

    if duration < 2:
        await message.answer(
            "⚠️ Ovozli xabar juda qisqa (kamida 2 soniya gapiring). Qayta yuboring yoki /cancel bosing:"
        )
        return
    if duration > MAX_VOICE_SECONDS or (voice.file_size and voice.file_size > MAX_VOICE_BYTES):
        await message.answer(
            "⚠️ Ovozli xabar juda katta (maksimal 3 daqiqa / 5 MB). Qisqaroq yuboring:"
        )
        return

    data = await state.get_data()
    prompt = data.get("prompt", DEFAULT_SPEAKING_PROMPT)

    wait_msg = await message.answer(
        "🎧 <b>Ovozli xabar tinglanmoqda va baholanmoqda...</b>",
        parse_mode="HTML",
    )

    try:
        audio_buf = BytesIO()
        await message.bot.download(voice.file_id, destination=audio_buf)
        audio_bytes = audio_buf.getvalue()

        async with async_session_factory() as session:
            user_repo = UserRepository(session)
            user = await user_repo.get_by_telegram_id(message.from_user.id)
            if not user:
                user = await user_repo.create_user(
                    telegram_id=message.from_user.id,
                    username=message.from_user.username,
                    first_name=message.from_user.first_name,
                )
                await session.commit()

            service = SpeakingService(session)
            eval_res = await service.evaluate_and_record(
                user_id=user.id,
                question_prompt=prompt,
                transcript_text="",
                audio_file_ref=voice.file_id,
                duration_sec=duration,
                audio_bytes=audio_bytes,
                audio_mime_type=voice.mime_type or "audio/ogg",
            )
            await session.commit()
    finally:
        await wait_msg.delete()

    sc = eval_res.scores
    report = (
        f"🎙 <b>Speaking Tahlili Natijasi!</b>\n\n"
        f"📊 <b>Ball: Band {sc.overall_band}</b> (Nutq davomiyligi: {duration}s)\n"
        f"• Fluency &amp; Coherence: <code>{sc.fluency_cohesion}</code>\n"
        f"• Lexical Resource: <code>{sc.lexical_resource}</code>\n"
        f"• Grammar Accuracy: <code>{sc.grammar}</code>\n"
        f"• Pronunciation: <code>{sc.pronunciation}</code>\n\n"
        f"📝 <b>Siz aytgan fikr (Transkript):</b>\n<i>{esc(eval_res.transcript)}</i>\n\n"
        f"✨ <b>Tabiiyroq (Native-like) variant:</b>\n<i>{esc(eval_res.better_version)}</i>\n\n"
    )

    if eval_res.pronunciation_notes:
        report += "🗣 <b>Talaffuz bo'yicha maslahat:</b>\n"
        for p in eval_res.pronunciation_notes:
            report += f"• <code>{esc(p.word)}</code> ➔ {esc(p.tip_uz)}\n"

    report += f"\n❓ <b>Keyingi savol (Follow-up):</b>\n<i>{esc(eval_res.follow_up_question)}</i>"

    chunks = split_message(report)
    for idx, chunk in enumerate(chunks):
        kb = get_main_menu_keyboard() if idx == len(chunks) - 1 else None
        await message.answer(chunk, reply_markup=kb, parse_mode="HTML")
    await state.clear()


@router.message(
    SpeakingSessionState.waiting_for_voice,
    F.text,
    ~F.text.startswith("/"),
    ~F.text.in_(MAIN_MENU_BUTTONS),
)
async def handle_text_when_voice_expected(message: types.Message) -> None:
    await message.answer(
        "⚠️ Iltimos, matn emas, <b>ovozli xabar (voice message)</b> yuboring.\n"
        "<i>Chiqish uchun /cancel bosing yoki menyudan boshqa bo'limni tanlang.</i>",
        parse_mode="HTML",
    )
