"""Arabic-Indic digits and the separators that go with them.

Three digit sets show up in Arabic text: ASCII ``0123456789``, the Arabic-Indic set
``٠١٢٣٤٥٦٧٨٩`` used across the Arab world, and the Eastern Arabic-Indic (Persian) set
``۰۱۲۳۴۵۶۷۸۹`` used in Iran and, in places, in the Gulf. Mixing them inside one document is
common, and so is a number typed with the wrong separator, so this module converts the whole
family in one pass rather than per character.
"""

from __future__ import annotations

#: The Arabic-Indic digits, in order. Code points U+0660 to U+0669.
ARABIC_DIGITS = "\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669"

#: The Eastern Arabic-Indic (Persian) digits, in order. Code points U+06F0 to U+06F9.
PERSIAN_DIGITS = "\u06f0\u06f1\u06f2\u06f3\u06f4\u06f5\u06f6\u06f7\u06f8\u06f9"

ASCII_DIGITS = "0123456789"

#: The Arabic decimal separator, U+066B, and the thousands separator, U+066C.
ARABIC_DECIMAL = "\u066b"
ARABIC_THOUSANDS = "\u066c"

#: The Arabic percent sign, U+066A, and the Arabic date separator, U+066D.
ARABIC_PERCENT = "\u066a"

_STYLES = {
    "arabic": ARABIC_DIGITS,
    "persian": PERSIAN_DIGITS,
    "eastern": PERSIAN_DIGITS,
    "ascii": ASCII_DIGITS,
}

_TO_ASCII = {}
for _set in (ARABIC_DIGITS, PERSIAN_DIGITS):
    for _index, _char in enumerate(_set):
        _TO_ASCII[_char] = ASCII_DIGITS[_index]

_SEPARATORS = {
    ARABIC_DECIMAL: ".",
    ARABIC_THOUSANDS: ",",
    "\u060c": ",",
    ARABIC_PERCENT: "%",
}


def has_arabic_digits(text: str) -> bool:
    """True when ``text`` holds at least one Arabic-Indic or Persian digit."""
    return any(char in _TO_ASCII for char in text)


def digit_style(text: str) -> str:
    """The digit set ``text`` uses: ``"ascii"``, ``"arabic"``, ``"persian"`` or ``"mixed"``.

    Text with no digits at all returns ``""``, because there is nothing to name.
    """
    seen = set()
    for char in text:
        if char in ARABIC_DIGITS:
            seen.add("arabic")
        elif char in PERSIAN_DIGITS:
            seen.add("persian")
        elif char in ASCII_DIGITS:
            seen.add("ascii")
    if not seen:
        return ""
    if len(seen) == 1:
        return seen.pop()
    return "mixed"


def to_ascii(text: str, decimal_sep: str = ".", thousands_sep: str = ",") -> str:
    """Rewrite every digit in ``text`` as ASCII, and the Arabic separators as ASCII ones.

    Arabic letters and everything else are left alone, so a line that mixes prose and
    numbers converts cleanly. Pass empty strings for the separators to drop them instead of
    replacing them.
    """
    out = []
    for char in text:
        mapped = _TO_ASCII.get(char)
        if mapped is not None:
            out.append(mapped)
        elif char in (ARABIC_DECIMAL, ".") and decimal_sep != ".":
            out.append(decimal_sep)
        elif char in (ARABIC_THOUSANDS, ",") and thousands_sep != ",":
            out.append(thousands_sep)
        elif char in _SEPARATORS and char not in (".", ","):
            out.append(_SEPARATORS[char])
        else:
            out.append(char)
    return "".join(out)


def to_arabic(
    text: str,
    style: str = "arabic",
    decimal_sep: str = ARABIC_DECIMAL,
    thousands_sep: str = ARABIC_THOUSANDS,
) -> str:
    """Rewrite every ASCII digit in ``text`` in the chosen digit set.

    ``style`` is ``"arabic"`` for the Arabic-Indic digits, ``"persian"`` (or ``"eastern"``)
    for the Eastern Arabic-Indic ones. A period or comma that sits between two digits is
    treated as a number separator and rewritten too; one that sits anywhere else, as in a
    sentence ending, is left alone.
    """
    digits = _STYLES.get(style)
    if digits is None:
        raise ValueError(
            "unknown digit style %r; use %s" % (style, ", ".join(sorted(_STYLES)))
        )
    out = []
    for index, char in enumerate(text):
        if char in ASCII_DIGITS:
            out.append(digits[ASCII_DIGITS.index(char)])
            continue
        if char in (".", ",") and _between_digits(text, index):
            out.append(decimal_sep if char == "." else thousands_sep)
            continue
        out.append(char)
    return "".join(out)


def _between_digits(text: str, index: int) -> bool:
    if index == 0 or index + 1 >= len(text):
        return False
    return text[index - 1] in ASCII_DIGITS and text[index + 1] in ASCII_DIGITS
