import datetime
import unittest
from unittest.mock import AsyncMock, MagicMock, patch
from aiogram import Bot
from aiogram.methods import SendMessage
from aiogram.types import Chat, Message, Update, User
from src.bot.dispatcher import create_dispatcher
from src.bot.keyboards.main import (
    MENU_LISTENING,
    MENU_PREMIUM,
    MENU_SETTINGS,
    MENU_SPEAKING,
    MENU_WRITING,
)


def make_text_update(text: str, update_id: int = 1, user_id: int = 1001) -> Update:
    return Update(
        update_id=update_id,
        message=Message(
            message_id=update_id,
            date=datetime.datetime.now(datetime.timezone.utc),
            chat=Chat(id=user_id, type="private"),
            from_user=User(id=user_id, is_bot=False, first_name="Test"),
            text=text,
        ),
    )


class TestBotMenuAndFSMFlows(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self) -> None:
        self.dp = create_dispatcher()
        self.bot = MagicMock(spec=Bot)
        self.sent_messages: list[SendMessage] = []

        async def fake_call(method, request_timeout=None):
            if isinstance(method, SendMessage):
                self.sent_messages.append(method)
                return Message(
                    message_id=len(self.sent_messages),
                    date=datetime.datetime.now(datetime.timezone.utc),
                    chat=Chat(id=1001, type="private"),
                    text=method.text,
                )
            return True

        self.bot.side_effect = fake_call
        self.bot.__call__ = AsyncMock(side_effect=fake_call)

    async def test_switching_menu_buttons_never_traps_fsm(self) -> None:
        # 1. Speaking rejimiga kirish
        await self.dp.feed_update(self.bot, make_text_update(MENU_SPEAKING, 1))
        self.assertIn("Speaking Simulyatori", self.sent_messages[-1].text)
        self.assertEqual(self.sent_messages[-1].parse_mode, "HTML")

        # 2. Speaking rejimida oddiy matn yuborilsa -> ovozli xabar so'raydi va raw ** bo'lmaydi
        await self.dp.feed_update(self.bot, make_text_update("salom", 2))
        self.assertIn("ovozli xabar", self.sent_messages[-1].text)
        self.assertNotIn("**", self.sent_messages[-1].text)
        self.assertEqual(self.sent_messages[-1].parse_mode, "HTML")

        # 3. Speaking ichidan 🎧 Listening bosilsa -> bloklanmasdan Listening ochilishi kerak!
        await self.dp.feed_update(self.bot, make_text_update(MENU_LISTENING, 3))
        self.assertIn("Listening Moduli", self.sent_messages[-1].text)

        # 4. Writing rejimiga kirish
        await self.dp.feed_update(self.bot, make_text_update(MENU_WRITING, 4))
        self.assertIn("IELTS Writing Task 2", self.sent_messages[-1].text)

        # 5. Qisqa matn -> ogohlantirish
        await self.dp.feed_update(self.bot, make_text_update("salom", 5))
        self.assertIn("Insho juda qisqa", self.sent_messages[-1].text)

        # 6. Writing ichidan ⚙️ Sozlamalar yoki 💎 Premium bosilsa -> Writing dan chiqib ketishi kerak!
        await self.dp.feed_update(self.bot, make_text_update(MENU_PREMIUM, 6))
        self.assertIn("Pro Obuna", self.sent_messages[-1].text)

        # 7. Idle holatda "salom" yozilsa -> insho xatosi emas, salomlashish menyusi chiqishi kerak
        await self.dp.feed_update(self.bot, make_text_update("salom", 7))
        self.assertIn("Salom!", self.sent_messages[-1].text)

        # 8. ⚙️ Sozlamalar ishlashi kerak
        await self.dp.feed_update(self.bot, make_text_update(MENU_SETTINGS, 8))
        self.assertIn("Sozlamalar", self.sent_messages[-1].text)

        # 9. /cancel holatni tozalashi kerak
        await self.dp.feed_update(self.bot, make_text_update("/cancel", 9))
        self.assertIn("bekor qilindi", self.sent_messages[-1].text)


if __name__ == "__main__":
    unittest.main()
