from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from src.bot.keyboards.main import (
    MAIN_MENU_BUTTONS,
    MENU_WRITING,
    get_main_menu_keyboard,
)
from src.bot.states.writing_speaking import WritingSessionState
from src.bot.utils import esc, split_message
from src.db.repositories.user_repo import UserRepository
from src.db.session import async_session_factory
from src.modules.writing.service import WritingService

router = Router(name="writing_router")

DEFAULT_WRITING_PROMPT = (
    "Some people believe that unpaid community service should be a compulsory part of high school programmes. "
    "To what extent do you agree or disagree?"
)


@router.message(Command("writing"))
@router.message(F.text == MENU_WRITING)
async def start_writing_flow(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    text = (
        "✍️ <b>IELTS Writing Task 2 Mashqi</b>\n\n"
        f"📌 <b>Mavzu:</b>\n<i>{esc(DEFAULT_WRITING_PROMPT)}</i>\n\n"
        "📝 <b>Ko'rsatma:</b>\n"
        "Kamida 150-250 so'zdan iborat inshongizni shu yerga matn shaklida yuboring.\n"
        "AI uni rasmiy 4 ta mezon bo'yicha baholaydi va grammatik xatolaringizni ko'rsatadi.\n\n"
        "<i>Bekor qilish uchun /cancel yozing yoki menyudan boshqa bo'limni tanlang.</i>"
    )
    await state.set_state(WritingSessionState.waiting_for_essay)
    await state.update_data(prompt=DEFAULT_WRITING_PROMPT)
    await message.answer(text, reply_markup=get_main_menu_keyboard(), parse_mode="HTML")


@router.message(
    WritingSessionState.waiting_for_essay,
    F.text,
    ~F.text.startswith("/"),
    ~F.text.in_(MAIN_MENU_BUTTONS),
)
async def process_writing_submission(message: types.Message, state: FSMContext) -> None:
    student_text = message.text.strip()
    words_count = len(student_text.split())

    if words_count < 20:
        await message.answer(
            "⚠️ Insho juda qisqa (kamida 20 ta so'z yozing). "
            "Iltimos, to'liqroq fikr bildiring yoki chiqish uchun /cancel bosing."
        )
        return

    data = await state.get_data()
    prompt = data.get("prompt", DEFAULT_WRITING_PROMPT)

    wait_msg = await message.answer(
        "⏳ <b>Insho tahlil qilinmoqda (IELTS mezonlari asosida)...</b>",
        parse_mode="HTML",
    )

    try:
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

            service = WritingService(session)
            eval_res = await service.evaluate_and_record(
                user_id=user.id,
                task_prompt=prompt,
                student_text=student_text,
                task_type="ielts_task_2",
            )
            await session.commit()
    finally:
        await wait_msg.delete()

    sc = eval_res.scores
    report = (
        f"🎯 <b>Writing Tahlili Yakunlandi!</b>\n\n"
        f"📊 <b>Ball: Band {sc.overall_band}</b> (So'zlar: {eval_res.word_count} ta)\n"
        f"• Task Response: <code>{sc.task_response}</code>\n"
        f"• Coherence &amp; Cohesion: <code>{sc.coherence_cohesion}</code>\n"
        f"• Lexical Resource: <code>{sc.lexical_resource}</code>\n"
        f"• Grammar Accuracy: <code>{sc.grammatical_range_accuracy}</code>\n\n"
        f"🌟 <b>Kuchli tomonlari:</b>\n{esc(eval_res.strengths_uz)}\n\n"
    )

    if eval_res.corrections:
        report += "🛠 <b>Tuzatilgan xatolar:</b>\n"
        for c in eval_res.corrections[:3]:
            report += (
                f"❌ <i>{esc(c.original)}</i>\n"
                f"✅ <b>{esc(c.corrected)}</b>\n"
                f"💡 {esc(c.explanation_uz)}\n\n"
            )

    if eval_res.vocab_upgrades:
        report += "💎 <b>So'z boyligini oshirish (C1 / Band 7.5+):</b>\n"
        for v in eval_res.vocab_upgrades[:3]:
            report += f"• <code>{esc(v.basic)}</code> ➔ <b>{esc(v.upgraded)}</b> ({esc(v.meaning_uz)})\n"

    report += f"\n📖 <b>Model Answer (Band 8.5+):</b>\n<i>{esc(eval_res.model_answer[:600])}</i>\n"

    chunks = split_message(report)
    for idx, chunk in enumerate(chunks):
        kb = get_main_menu_keyboard() if idx == len(chunks) - 1 else None
        await message.answer(chunk, reply_markup=kb, parse_mode="HTML")
    await state.clear()
