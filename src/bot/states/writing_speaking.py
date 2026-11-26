from aiogram.fsm.state import State, StatesGroup


class WritingSessionState(StatesGroup):
    waiting_for_essay = State()


class SpeakingSessionState(StatesGroup):
    waiting_for_voice = State()
