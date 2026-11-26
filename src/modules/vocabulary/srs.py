from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


@dataclass
class SRSResult:
    ease_factor: float
    interval_days: int
    repetitions: int
    lapses: int
    next_review_at: datetime


class SM2Algorithm:
    """
    SuperMemo-2 (SM-2) Spaced Repetition algoritmi.
    Rating (baho):
    - 1: Again (butkul eslay olmadi, interval 1 kunga qaytadi)
    - 2: Hard (qiynalib esladi, interval kichik o'sadi)
    - 3: Good (yaxshi esladi, normal interval)
    - 4: Easy (juda oson, interval sezilarli kattalashadi)
    """

    MIN_EASE_FACTOR = 1.3
    DEFAULT_EASE_FACTOR = 2.5

    @classmethod
    def calculate(
        cls,
        rating: int,  # 1..4
        current_ease_factor: float = DEFAULT_EASE_FACTOR,
        repetitions: int = 0,
        interval_days: int = 1,
        lapses: int = 0,
    ) -> SRSResult:
        now = datetime.now(timezone.utc)

        # SM-2 dagi q = 0..5 shkalasiga moslash:
        # rating: 1 -> q=1, 2 -> q=3, 3 -> q=4, 4 -> q=5
        q_map = {1: 1, 2: 3, 3: 4, 4: 5}
        q = q_map.get(rating, 3)

        if q < 3:
            # Xato yoki eslay olmadi (Again)
            new_repetitions = 0
            new_interval = 1
            new_lapses = lapses + 1
            new_ease = max(cls.MIN_EASE_FACTOR, current_ease_factor - 0.2)
        else:
            # Muvaffaqiyatli takrorlash (Hard / Good / Easy)
            new_repetitions = repetitions + 1
            new_lapses = lapses

            if new_repetitions == 1:
                new_interval = 1
            elif new_repetitions == 2:
                new_interval = 6
            else:
                new_interval = int(round(interval_days * current_ease_factor))

            # Yangi Ease Factorni hisoblash: EF' = EF + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02))
            ef_delta = 0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)
            new_ease = max(cls.MIN_EASE_FACTOR, current_ease_factor + ef_delta)

            # Agar Easy bo'lsa qo'shimcha bonus kun
            if rating == 4:
                new_interval = int(round(new_interval * 1.3))

        next_review_at = now + timedelta(days=new_interval)

        return SRSResult(
            ease_factor=round(new_ease, 2),
            interval_days=max(1, new_interval),
            repetitions=new_repetitions,
            lapses=new_lapses,
            next_review_at=next_review_at,
        )
