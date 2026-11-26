import uuid
from aiogram import F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from src.bot.keyboards.main import MENU_VOCAB, get_main_menu_keyboard
from src.bot.utils import esc
from src.db.repositories.user_repo import UserRepository
from src.db.session import async_session_factory
from src.modules.vocabulary.service import VocabularyService

router = Router(name="vocabulary_router")


def get_srs_rating_keyboard(uv_id: uuid.UUID) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🔴 Eslolmadim (Again)", callback_data=f"srs:{uv_id}:1"),
                InlineKeyboardButton(text="🟠 Qiyin (Hard)", callback_data=f"srs:{uv_id}:2"),
            ],
            [
                InlineKeyboardButton(text="🟢 Yaxshi (Good)", callback_data=f"srs:{uv_id}:3"),
                InlineKeyboardButton(text="⚡️ Oson (Easy)", callback_data=f"srs:{uv_id}:4"),
            ],
        ]
    )


@router.message(Command("vocab"))
@router.message(F.text == MENU_VOCAB)
async def start_vocab_review(message: types.Message, state: FSMContext) -> None:
    await state.clear()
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

        service = VocabularyService(session)
        due_cards = await service.get_due_cards(user.id, limit=5)

        if not due_cards:
            await service.add_word(
                user_id=user.id,
                lemma="sustainable",
                part_of_speech="adjective",
                meaning_uz="barqaror, uzoq muddat davom eta oladigan",
                ipa="/səˈsteɪnəbl/",
                example="Sustainable agriculture protects future generations.",
            )
            await service.add_word(
                user_id=user.id,
                lemma="transform",
                part_of_speech="verb",
                meaning_uz="tubdan o'zgartirmoq, rivojlantirmoq",
                ipa="/trænsˈfɔːm/",
                example="Modern AI transforms how we learn English.",
            )
            await session.commit()
            due_cards = await service.get_due_cards(user.id, limit=5)

        if not due_cards:
            await message.answer(
                "🎉 <b>Bugun takrorlash uchun so'zlar yo'q!</b>\n"
                "Reading va boshqa bo'limlardan yangi so'zlar qo'shishingiz mumkin.",
                reply_markup=get_main_menu_keyboard(),
                parse_mode="HTML",
            )
            return

        card = due_cards[0]
        card_text = (
            f"🎴 <b>So'z kartochkasi (1/{len(due_cards)}):</b>\n\n"
            f"🔤 <b>{esc(card.vocab_item.lemma)}</b> ({esc(card.vocab_item.part_of_speech)})\n"
            f"🗣 Talaffuz: <code>{esc(card.vocab_item.ipa or '-')}</code>\n\n"
            f"O'zbekcha ma'nosini eslashga harakat qiling..."
        )

        flip_kb = InlineKeyboardMarkup(
            inline_keyboard=[
                [
                    InlineKeyboardButton(
                        text="👁 Javobni ko'rish",
                        callback_data=f"vocab_flip:{card.id}",
                    )
                ]
            ]
        )

        await message.answer(card_text, reply_markup=flip_kb, parse_mode="HTML")


@router.callback_query(F.data.startswith("vocab_flip:"))
async def handle_vocab_flip(callback: types.CallbackQuery) -> None:
    uv_id_str = callback.data.split(":")[1]
    uv_id = uuid.UUID(uv_id_str)

    async with async_session_factory() as session:
        service = VocabularyService(session)
        uv = await service.get_card_by_id(uv_id)

    if not uv:
        await callback.answer("Kartochka topilmadi.", show_alert=True)
        return

    example_line = ""
    if uv.vocab_item.examples_json:
        example_text = uv.vocab_item.examples_json[0].get("text", "")
        if example_text:
            example_line = f"\n💬 <b>Misol:</b> <i>{esc(example_text)}</i>\n"

    card_back_text = (
        f"🔤 <b>{esc(uv.vocab_item.lemma)}</b> ({esc(uv.vocab_item.part_of_speech)})\n"
        f"🗣 Talaffuz: <code>{esc(uv.vocab_item.ipa or '-')}</code>\n\n"
        f"📖 <b>Ma'nosi:</b> {esc(uv.vocab_item.meaning_uz)}\n"
        f"{example_line}\n"
        f"Baholang, bu so'zni qanchalik yaxshi esladingiz?"
    )

    await callback.message.edit_text(
        card_back_text,
        reply_markup=get_srs_rating_keyboard(uv_id),
        parse_mode="HTML",
    )
    await callback.answer()


@router.callback_query(F.data.startswith("srs:"))
async def handle_srs_rating(callback: types.CallbackQuery) -> None:
    parts = callback.data.split(":")
    uv_id = uuid.UUID(parts[1])
    rating = int(parts[2])

    async with async_session_factory() as session:
        service = VocabularyService(session)
        uv = await service.get_card_by_id(uv_id)
        if not uv:
            await callback.answer("Kartochka topilmadi.", show_alert=True)
            return

        review_result = await service.submit_review(
            user_vocab_id=uv_id,
            rating=rating,
            current_ease_factor=uv.ease_factor,
            repetitions=uv.repetitions,
            interval_days=uv.interval_days,
            lapses=uv.lapses,
        )
        await session.commit()

    rating_labels = {1: "Again", 2: "Hard", 3: "Good", 4: "Easy"}
    label = rating_labels.get(rating, "Good")
    await callback.message.edit_text(
        f"✅ Saqlandi: <b>{label}</b>!\n"
        f"Keyingi takrorlash: <b>{review_result.new_interval_days} kundan keyin</b> ({review_result.next_review_at_str} UTC).",
        parse_mode="HTML",
    )
    await callback.answer()
