from aiogram.fsm.state import State, StatesGroup


class ReadingSessionState(StatesGroup):
    viewing_passage = State()
    answering_question = State()


class VocabReviewState(StatesGroup):
    showing_front = State()
    showing_back = State()
