from src.bot.dispatcher import create_dispatcher
from src.bot.keyboards.main import get_main_menu_keyboard, get_track_keyboard, get_level_keyboard


def test_dispatcher_creation():
    dp = create_dispatcher()
    assert dp is not None
    # 3 ta asosiy router kiritilgan bo'lishi kerak
    assert len(dp.sub_routers) == 3


def test_keyboards():
    menu_kb = get_main_menu_keyboard()
    assert len(menu_kb.keyboard) == 4

    track_kb = get_track_keyboard()
    assert len(track_kb.inline_keyboard) == 2

    ielts_lvl_kb = get_level_keyboard("ielts")
    assert len(ielts_lvl_kb.inline_keyboard) == 2

    cefr_lvl_kb = get_level_keyboard("cefr")
    assert len(cefr_lvl_kb.inline_keyboard) == 3
