"""Every decimal digit block Unicode has, with the code point of its zero.

Generated from the Unicode Character Database, not from the interpreter running this code and
not typed by hand: a table of 77 code points typed by hand is a table with a wrong digit in it
somewhere, and a table taken from :mod:`unicodedata` is only as new as the Python it runs on.
Every row is a character whose Unicode name ends in ``DIGIT ZERO`` and whose category is ``Nd``,
with the name in lower case and the ``DIGIT ZERO`` removed. The ten digits of a block are the
zero and the nine code points after it.

The file was built from ``UnicodeData.txt`` for Unicode 18.0.0, from
https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt. A test checks the table against
:func:`unicodedata` for every code point in Unicode, and another fails when the interpreter
running the tests knows a newer Unicode than this table does.
"""

from __future__ import annotations

#: The Unicode version this table was generated from.
UNICODE_VERSION = "18.0.0"

#: ``(name, zero)`` for every block whose characters are Unicode decimal digits (category Nd).
DIGIT_BLOCKS = (
    ("ascii", 0x00030),
    ("arabic-indic", 0x00660),
    ("extended arabic-indic", 0x006F0),
    ("nko", 0x007C0),
    ("devanagari", 0x00966),
    ("bengali", 0x009E6),
    ("gurmukhi", 0x00A66),
    ("gujarati", 0x00AE6),
    ("oriya", 0x00B66),
    ("tamil", 0x00BE6),
    ("telugu", 0x00C66),
    ("kannada", 0x00CE6),
    ("malayalam", 0x00D66),
    ("sinhala lith", 0x00DE6),
    ("thai", 0x00E50),
    ("lao", 0x00ED0),
    ("tibetan", 0x00F20),
    ("myanmar", 0x01040),
    ("myanmar shan", 0x01090),
    ("khmer", 0x017E0),
    ("mongolian", 0x01810),
    ("limbu", 0x01946),
    ("new tai lue", 0x019D0),
    ("tai tham hora", 0x01A80),
    ("tai tham tham", 0x01A90),
    ("balinese", 0x01B50),
    ("sundanese", 0x01BB0),
    ("lepcha", 0x01C40),
    ("ol chiki", 0x01C50),
    ("vai", 0x0A620),
    ("saurashtra", 0x0A8D0),
    ("kayah li", 0x0A900),
    ("javanese", 0x0A9D0),
    ("myanmar tai laing", 0x0A9F0),
    ("cham", 0x0AA50),
    ("meetei mayek", 0x0ABF0),
    ("fullwidth", 0x0FF10),
    ("osmanya", 0x104A0),
    ("hanifi rohingya", 0x10D30),
    ("garay", 0x10D40),
    ("brahmi", 0x11066),
    ("sora sompeng", 0x110F0),
    ("chakma", 0x11136),
    ("sharada", 0x111D0),
    ("khudawadi", 0x112F0),
    ("newa", 0x11450),
    ("tirhuta", 0x114D0),
    ("modi", 0x11650),
    ("takri", 0x116C0),
    ("myanmar pao", 0x116D0),
    ("myanmar eastern pwo karen", 0x116DA),
    ("ahom", 0x11730),
    ("warang citi", 0x118E0),
    ("dives akuru", 0x11950),
    ("sunuwar", 0x11BF0),
    ("bhaiksuki", 0x11C50),
    ("masaram gondi", 0x11D50),
    ("gunjala gondi", 0x11DA0),
    ("tolong siki", 0x11DE0),
    ("kawi", 0x11F50),
    ("gurung khema", 0x16130),
    ("mro", 0x16A60),
    ("tangsa", 0x16AC0),
    ("pahawh hmong", 0x16B50),
    ("kirat rai", 0x16D70),
    ("outlined", 0x1CCF0),
    ("mathematical bold", 0x1D7CE),
    ("mathematical double-struck", 0x1D7D8),
    ("mathematical sans-serif", 0x1D7E2),
    ("mathematical sans-serif bold", 0x1D7EC),
    ("mathematical monospace", 0x1D7F6),
    ("nyiakeng puachue hmong", 0x1E140),
    ("wancho", 0x1E2F0),
    ("nag mundari", 0x1E4F0),
    ("ol onal", 0x1E5F1),
    ("adlam", 0x1E950),
    ("segmented", 0x1FBF0),
)
