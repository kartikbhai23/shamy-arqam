"""Command line entry point.

    shamy-arqam "السعر ١٢٣٤٫٥"          digits and separators to ASCII
    shamy-arqam --to-arabic 1234.5        ... and the other way round
    shamy-arqam --words 1234              numbers as Egyptian Arabic words
    shamy-arqam --parse ١٬٢٣٤٫٥           read one number, print it as a decimal
    shamy-arqam --format 1234567 --to-arabic
"""

from __future__ import annotations

import argparse
import sys

from . import __version__, format_number, parse_number, to_arabic, to_ascii, to_words


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="shamy_arqam",
        description="Convert Arabic digits and separators, and write numbers out in words.",
    )
    parser.add_argument("text", nargs="*", help="text or number to work on; reads standard input when empty")
    parser.add_argument("--to-arabic", action="store_true", help="write ASCII digits in the Arabic-Indic set")
    parser.add_argument("--to-persian", action="store_true", help="write ASCII digits in the Eastern Arabic-Indic set")
    parser.add_argument("--words", action="store_true", help="write the number out in Egyptian Arabic words")
    parser.add_argument("--parse", action="store_true", help="read the number and print it as a decimal")
    parser.add_argument("--format", action="store_true", help="read the number and print it grouped")
    parser.add_argument("--no-grouping", action="store_true", help="do not split the integer part into threes")
    parser.add_argument("--version", action="version", version="shamy-arqam " + __version__)
    args = parser.parse_args(argv)

    text = " ".join(args.text) if args.text else sys.stdin.read().strip()
    if not text:
        parser.error("nothing to work on: pass text or pipe it in")

    grouping = not args.no_grouping
    try:
        if args.words:
            result = to_words(parse_number(text))
        elif args.parse:
            result = format(parse_number(text), "f")
        elif args.format:
            style = "persian" if args.to_persian else "arabic" if args.to_arabic else "ascii"
            result = format_number(parse_number(text), style=style, grouping=grouping)
        elif args.to_persian:
            result = to_arabic(text, style="persian")
        elif args.to_arabic:
            result = to_arabic(text)
        else:
            result = to_ascii(text)
    except (TypeError, ValueError) as error:
        sys.stderr.write("error: %s\n" % error)
        return 1
    sys.stdout.write(result if result.endswith("\n") else result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
