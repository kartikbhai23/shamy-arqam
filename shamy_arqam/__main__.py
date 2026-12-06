"""Command line entry point.

    shamy-arqam "السعر ١٢٣٤٫٥"          digits and separators to ASCII
    shamy-arqam --to arabic 1234.5        ... and the other way round
    shamy-arqam --to devanagari 1234.5    any of the world's digit systems
    shamy-arqam --systems                 list them
    shamy-arqam --detect "١٢٣"            say which system the text is in
    shamy-arqam --words 1234              numbers as Egyptian Arabic words
    shamy-arqam --parse ١٬٢٣٤٫٥           read one number, print it as a decimal
    shamy-arqam --format 1234567 --to arabic
"""

from __future__ import annotations

import argparse
import sys

from . import (
    __version__,
    detect_systems,
    digit_style,
    digit_systems,
    format_number,
    parse_number,
    to_ascii,
    to_digits,
    to_words,
)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="shamy_arqam",
        description="Convert digits and separators between any of the world's decimal systems, and write numbers out in Arabic words.",
    )
    parser.add_argument("text", nargs="*", help="text or number to work on; reads standard input when empty")
    parser.add_argument(
        "--to",
        metavar="STYLE",
        help='write the digits in this system: "arabic", "persian", "devanagari", "thai", "fullwidth", ...',
    )
    parser.add_argument("--to-arabic", action="store_true", help="short for --to arabic")
    parser.add_argument("--to-persian", action="store_true", help="short for --to persian")
    parser.add_argument("--systems", action="store_true", help="list the digit systems and exit")
    parser.add_argument("--detect", action="store_true", help="say which digit system the text is in")
    parser.add_argument("--words", action="store_true", help="write the number out in Egyptian Arabic words")
    parser.add_argument("--parse", action="store_true", help="read the number and print it as a decimal")
    parser.add_argument("--format", action="store_true", help="read the number and print it grouped")
    parser.add_argument("--no-grouping", action="store_true", help="do not split the integer part into threes")
    parser.add_argument("--version", action="version", version="shamy-arqam " + __version__)
    args = parser.parse_args(argv)

    if args.systems:
        sys.stdout.write("\n".join(digit_systems()) + "\n")
        return 0

    text = " ".join(args.text) if args.text else sys.stdin.read().strip()
    if not text:
        parser.error("nothing to work on: pass text or pipe it in")

    grouping = not args.no_grouping
    style = args.to or ("persian" if args.to_persian else "arabic" if args.to_arabic else None)
    try:
        if args.detect:
            found = detect_systems(text)
            result = digit_style(text) + (" (%s)" % ", ".join(found) if len(found) > 1 else "")
        elif args.words:
            result = to_words(parse_number(text))
        elif args.parse:
            result = format(parse_number(text), "f")
        elif args.format:
            result = format_number(parse_number(text), style=style or "ascii", grouping=grouping)
        elif style:
            result = to_digits(text, style=style)
        else:
            result = to_ascii(text)
    except (TypeError, ValueError) as error:
        sys.stderr.write("error: %s\n" % error)
        return 1
    sys.stdout.write(result if result.endswith("\n") else result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
