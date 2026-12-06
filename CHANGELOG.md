# Changelog

## 0.1.0

- `to_ascii` and `to_arabic` convert between the ASCII, Arabic-Indic and Eastern
  Arabic-Indic digit sets, with the Arabic decimal and thousands separators.
- `digit_style` and `has_arabic_digits` name what a line contains.
- `parse_number` reads a number out of Arabic text and returns a `Decimal`, refusing
  anything that is not cleanly a number; `is_number` answers without raising.
- `format_number` writes a number back grouped, in any of the three digit sets.
- `to_words` writes a number out in Egyptian Arabic, with the dual and plural forms above a
  thousand, and fractions read digit by digit.
- A command line for all of it.
