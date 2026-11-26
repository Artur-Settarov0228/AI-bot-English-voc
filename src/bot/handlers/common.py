from aiogram import F, Router, types
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from src.bot.keyboards.main import MENU_CANCEL, get_language_keyboard, get_main_menu_keyboard
from src.bot.states.onboarding import OnboardingState

router = Router(name="common_router")


@router.message(CommandStart())
async def handle_start(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    text = (
        "👋 <b>Assalomu alaykum! English AI Teacher botiga xush kelibsiz!</b>\n\n"
        "Ushbu bot sizga <b>IELTS</b> va <b>General English (CEFR)</b> bo'yicha "
        "Reading, Listening, Speaking, Writing va Vocabulary (SRS) ko'nikmalarini "
        "sun'iy intellekt yordamida o'rganishga yordam beradi.\n\n"
        "Iltimos, o'zingizga qulay tilni tanlang:"
    )
    await state.set_state(OnboardingState.choosing_language)
    await message.answer(text, reply_markup=get_language_keyboard(), parse_mode="HTML")


@router.message(Command("menu"))
async def handle_menu(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "📋 <b>Asosiy menyu</b> — kerakli bo'limni tanlang:",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("cancel"))
@router.message(F.text == MENU_CANCEL)
async def handle_cancel(message: types.Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        "❌ Joriy mashq bekor qilindi. Quyidagi menyudan boshqa bo'limni tanlashingiz mumkin:",
        reply_markup=get_main_menu_keyboard(),
        parse_mode="HTML",
    )


@router.message(Command("help"))
async def handle_help(message: types.Message) -> None:
    text = (
        "📚 <b>Mavjud bo'limlar va buyruqlar:</b>\n\n"
        "• /menu — Asosiy menyuni ochish\n"
        "• /cancel — Joriy mashqdan chiqish\n"
        "• 📖 <b>Reading</b> — Matn o'qish va tushunish mashqlari\n"
        "• 🎧 <b>Listening</b> — Audio eshitish va savollar\n"
        "• 🎙 <b>Speaking</b> — Ovozli xabar orqali nutqni baholash\n"
        "• ✍️ <b>Writing</b> — Insho va xatlar tahlili (IELTS / CEFR)\n"
        "• 🧠 <b>Vocabulary</b> — Kunlik so'z takrorlash (SRS)\n"
        "• 📊 <b>Progress</b> — Sizning natijalaringiz va o'sish dinamikangiz"
    )
    await message.answer(text, reply_markup=get_main_menu_keyboard(), parse_mode="HTML")
