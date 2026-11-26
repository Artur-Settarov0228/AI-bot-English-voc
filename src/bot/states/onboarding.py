from aiogram.fsm.state import State, StatesGroup


class OnboardingState(StatesGroup):
    choosing_language = State()
    choosing_track = State()
    choosing_level = State()
    setting_daily_goal = State()


class LearningState(StatesGroup):
    in_reading = State()
    in_listening = State()
    in_speaking = State()
    in_writing = State()
    in_vocab_review = State()
