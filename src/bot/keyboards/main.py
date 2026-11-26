from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    KeyboardButton,
    ReplyKeyboardMarkup,
)

MENU_READING = "📖 Reading"
MENU_LISTENING = "🎧 Listening"
MENU_SPEAKING = "🎙 Speaking"
MENU_WRITING = "✍️ Writing"
MENU_VOCAB = "🧠 Vocabulary (SRS)"
MENU_PROGRESS = "📊 Progress"
MENU_PREMIUM = "💎 Premium"
MENU_SETTINGS = "⚙️ Sozlamalar"
MENU_CANCEL = "❌ Bekor qilish"

MAIN_MENU_BUTTONS: frozenset[str] = frozenset(
    {
        MENU_READING,
        MENU_LISTENING,
        MENU_SPEAKING,
        MENU_WRITING,
        MENU_VOCAB,
        MENU_PROGRESS,
        MENU_PREMIUM,
        MENU_SETTINGS,
        MENU_CANCEL,
    }
)


def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
    keyboard = [
        [
            KeyboardButton(text=MENU_READING),
            KeyboardButton(text=MENU_LISTENING),
        ],
        [
            KeyboardButton(text=MENU_SPEAKING),
            KeyboardButton(text=MENU_WRITING),
        ],
        [
            KeyboardButton(text=MENU_VOCAB),
            KeyboardButton(text=MENU_PROGRESS),
        ],
        [
            KeyboardButton(text=MENU_PREMIUM),
            KeyboardButton(text=MENU_SETTINGS),
        ],
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


def get_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang:uz"),
                InlineKeyboardButton(text="🇬🇧 English", callback_data="lang:en"),
            ]
        ]
    )


def get_track_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🎯 IELTS Preparation", callback_data="track:ielts"),
            ],
            [
                InlineKeyboardButton(text="🌍 General English (CEFR)", callback_data="track:cefr"),
            ],
        ]
    )


def get_level_keyboard(track: str) -> InlineKeyboardMarkup:
    if track == "ielts":
        buttons = [
            [
                InlineKeyboardButton(text="Band 5.0 - 5.5", callback_data="lvl:5.5"),
                InlineKeyboardButton(text="Band 6.0 - 6.5", callback_data="lvl:6.5"),
            ],
            [
                InlineKeyboardButton(text="Band 7.0+", callback_data="lvl:7.5"),
                InlineKeyboardButton(text="🧪 Diagnostic Test", callback_data="lvl:test"),
            ],
        ]
    else:
        buttons = [
            [
                InlineKeyboardButton(text="A1 (Beginner)", callback_data="lvl:A1"),
                InlineKeyboardButton(text="A2 (Elementary)", callback_data="lvl:A2"),
            ],
            [
                InlineKeyboardButton(text="B1 (Intermediate)", callback_data="lvl:B1"),
                InlineKeyboardButton(text="B2 (Upper-Int)", callback_data="lvl:B2"),
            ],
            [
                InlineKeyboardButton(text="C1 (Advanced)", callback_data="lvl:C1"),
                InlineKeyboardButton(text="🧪 Daraja testi", callback_data="lvl:test"),
            ],
        ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)
