# shamy-arqam

Arabic digits, Arabic separators, and numbers written out in Egyptian Arabic.

Arabic text mixes three digit sets, and every Arabic-locale number carries its own decimal
and thousands separators. Getting those wrong turns an amount into a different amount, or a
CSV into mojibake. This library handles that family of problems and nothing else.

```python
>>> from shamy_arqam import to_ascii, to_arabic, parse_number, format_number, to_words
>>> to_ascii("السعر ١٢٣٤٫٥ جنيه")
'السعر 1234.5 جنيه'
>>> to_arabic("total 1234.5")
'total ١٢٣٤٫٥'
>>> parse_number("١٬٢٣٤٫٥")
Decimal('1234.5')
>>> format_number(1234567, style="arabic")
'١٬٢٣٤٬٥٦٧'
>>> to_words(1234)
'ألف وميتين وأربعة وتلاتين'
```

Pure Python, no dependencies, no network. Python 3.8 and up.

## Install

```
pip install shamy-arqam
```

## What it does

`to_ascii(text)` rewrites Arabic-Indic (`٠١٢٣`) and Eastern Arabic-Indic (`۰۱۲۳`) digits as
ASCII, and turns the Arabic decimal separator `٫` and thousands separator `٬` into `.` and
`,`. Letters and everything else are left alone, so a sentence that mixes prose and numbers
converts in one pass. Pass `decimal_sep=""` and `thousands_sep=""` to drop the separators
instead of replacing them.

`to_arabic(text, style="arabic")` goes the other way. `style="persian"` gives the Eastern
Arabic-Indic digits used in Iran. A period or comma between two digits is treated as a number
separator; one anywhere else, as at the end of a sentence, is left alone.

`parse_number(text)` reads one number and returns a `Decimal`. Arabic or ASCII digits,
grouping, either separator and a trailing percent sign are accepted. Anything that is not
cleanly a number raises `ValueError` instead of being half-read.

`format_number(value, style="ascii", grouping=True)` writes a number back, grouped in threes,
in the digit set you ask for. `is_number(text)` answers the same question as `parse_number`
without raising.

`to_words(number)` writes a number out in Egyptian Arabic words, up to a trillion.

## The words are Egyptian, and that is on purpose

The forms are the ones people say in Cairo: `اتنين`, `مية`, `تمانين`, `حداشر`. Above a
thousand the language's own dual and plural are used, not a mechanical suffix:

| Number | Words |
| --- | --- |
| 1 000 | ألف |
| 2 000 | ألفين |
| 3 000 | تلات آلاف |
| 11 000 | حداشر ألف |
| 100 000 | مية ألف |
| 5 000 000 | خمس ملايين |

The short combining forms are used in front of a counted noun (`تلات آلاف`, `تمن ملايين`),
the way the language does. A fraction is read digit by digit after `فاصلة` (`3.14` is
`تلاتة فاصلة واحد أربعة`), which is how a decimal is read aloud. A negative number is
prefixed with `سالب`.

## What it does not do

- **It does not write Modern Standard Arabic.** `اثنان`, `مائة` and `ثمانون` are a different
  register with different agreement rules, and mixing them into one table would produce text
  that reads wrong in both. The formal table is a separate job, not a flag on this one.
- **It does not guess at malformed numbers.** `1,23` and `12abc` raise rather than being
  repaired, because a wrong amount that looks right is the expensive kind of bug.
- **It does not handle money, currencies or units.** It writes numbers, not amounts with
  names attached.
- **A `float` is written from its shortest repr**, so `0.1 + 0.2` comes out as
  `0.30000000000000004`. That is the value the float actually holds. For money, pass a `str`
  or a `Decimal`.

## Command line

```
shamy-arqam "السعر ١٢٣٤٫٥"              # digits and separators to ASCII
shamy-arqam --to-arabic 1234.5           # ... and the other way round
shamy-arqam --to-persian 1234.5          # Eastern Arabic-Indic digits
shamy-arqam --words 1234                 # Egyptian Arabic words
shamy-arqam --parse ١٬٢٣٤٫٥              # read one number
shamy-arqam --format --to-arabic 1234567 # grouped, in Arabic digits
echo "١٢٣" | shamy-arqam                 # standard input
```

## Contributing

Good first issues are labelled in the tracker. Tests are plain pytest, no network:

```
pip install -e .[test]
pytest
```

## License

MIT.
