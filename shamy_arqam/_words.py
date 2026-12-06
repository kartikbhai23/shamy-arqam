"""Writing a number out in Egyptian Arabic words.

The forms here are the ones people say in Cairo, not the formal written ones: ``اتنين`` not
``اثنان``, ``مية`` not ``مائة``, ``تمانين`` not ``ثمانون``. Numbers above a thousand use the
dual and the plural the way the language actually does: ``ألف``, ``ألفين``, ``تلات آلاف``,
then ``حداشر ألف``. The formal register is a different table, not a flag on this one.
"""

from __future__ import annotations

from decimal import Decimal

ONES = ["صفر", "واحد", "اتنين", "تلاتة", "أربعة", "خمسة", "ستة", "سبعة", "تمانية", "تسعة"]

#: The short forms used in front of a counted noun: تلات آلاف, تمن ملايين, not تلاتة آلاف.
CONSTRUCT = {
    3: "تلات",
    4: "أربع",
    5: "خمس",
    6: "ست",
    7: "سبع",
    8: "تمن",
    9: "تسع",
    10: "عشر",
}

TEENS = {
    10: "عشرة",
    11: "حداشر",
    12: "اتناشر",
    13: "تلاتاشر",
    14: "أربعتاشر",
    15: "خمستاشر",
    16: "ستاشر",
    17: "سبعتاشر",
    18: "تمنتاشر",
    19: "تسعتاشر",
}

TENS = {
    20: "عشرين",
    30: "تلاتين",
    40: "أربعين",
    50: "خمسين",
    60: "ستين",
    70: "سبعين",
    80: "تمانين",
    90: "تسعين",
}

HUNDREDS = {
    100: "مية",
    200: "ميتين",
    300: "تلتمية",
    400: "أربعمية",
    500: "خمسمية",
    600: "ستمية",
    700: "سبعمية",
    800: "تمنمية",
    900: "تسعمية",
}

#: Each scale as (value, one, two, few), where ``few`` is the plural used after three to ten.
SCALES = [
    (10 ** 12, "تريليون", "تريليونين", "تريليونات"),
    (10 ** 9, "مليار", "مليارين", "مليارات"),
    (10 ** 6, "مليون", "مليونين", "ملايين"),
    (1000, "ألف", "ألفين", "آلاف"),
]

#: The largest number this module writes out.
LIMIT = 10 ** 15 - 1


def to_words(number) -> str:
    """Write ``number`` in Egyptian Arabic words.

    Accepts an ``int``, a numeric ``str``, a ``Decimal`` or a ``float``. A fraction is read
    digit by digit after ``فاصلة``, the way people read decimals aloud. Anything outside the
    supported range raises ``ValueError`` instead of producing a wrong word.
    """
    value = _as_decimal(number)
    if abs(value) >= LIMIT:
        raise ValueError("%s is outside the supported range, which stops below %d" % (number, LIMIT))
    sign = ""
    if value < 0:
        sign = "سالب "
        value = -value
    whole = int(value)
    fraction = value - whole
    text = _whole_words(whole)
    if fraction:
        digits = format(fraction, "f").split(".")[1].rstrip("0")
        spoken = " ".join(ONES[int(digit)] for digit in digits)
        text = text + " فاصلة " + spoken
    return sign + text


def _as_decimal(number) -> Decimal:
    if isinstance(number, bool):
        raise TypeError("to_words() expects a number, got bool")
    if isinstance(number, Decimal):
        return number
    if isinstance(number, float):
        return Decimal(str(number))
    try:
        return Decimal(number)
    except Exception:
        raise TypeError("to_words() expects a number, got %s" % type(number).__name__)


def _whole_words(value: int) -> str:
    if value == 0:
        return ONES[0]
    parts = []
    remaining = value
    for scale, one, two, few in SCALES:
        if remaining >= scale:
            count, remaining = divmod(remaining, scale)
            parts.append(_scale_words(count, one, two, few))
    if remaining:
        parts.append(_below_thousand(remaining))
    return " و".join(parts)


def _scale_words(count: int, one: str, two: str, few: str) -> str:
    if count == 1:
        return one
    if count == 2:
        return two
    if count in CONSTRUCT:
        return CONSTRUCT[count] + " " + few
    return _below_thousand(count) + " " + one


def _below_thousand(value: int) -> str:
    if value < 10:
        return ONES[value]
    if value < 20:
        return TEENS[value]
    if value < 100:
        tens = value - value % 10
        rest = value % 10
        if rest:
            return ONES[rest] + " و" + TENS[tens]
        return TENS[tens]
    hundreds = value - value % 100
    rest = value % 100
    if rest:
        return HUNDREDS[hundreds] + " و" + _below_thousand(rest)
    return HUNDREDS[hundreds]
