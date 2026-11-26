import math


def round_ielts_band(raw_score: float) -> float:
    """
    Rasmiy IELTS ballarini yaxlitlash qoidasi:
    - Kasr qismi < 0.25 bo'lsa -> pastki butun songa (masalan, 6.125 -> 6.0)
    - 0.25 <= kasr < 0.75 bo'lsa -> .5 ga (masalan, 6.25 -> 6.5, 6.625 -> 6.5)
    - Kasr >= 0.75 bo'lsa -> keyingi butun songa (masalan, 6.75 -> 7.0, 6.875 -> 7.0)
    """
    integer_part = math.floor(raw_score)
    fraction = raw_score - integer_part

    if fraction < 0.25:
        return float(integer_part)
    elif fraction < 0.75:
        return float(integer_part) + 0.5
    else:
        return float(integer_part + 1)
