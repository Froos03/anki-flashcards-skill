#!/usr/bin/env python3
"""Check that decks made by the skill follow the file format in SKILL.md.

Usage: python3 tests/check_deck.py DECK.txt [DECK.txt ...]
"""
import html
import re
import sys

SETTINGS = ["#separator:tab", "#html:true"]


def problems(path):
    with open(path, "rb") as f:
        try:
            text = f.read().decode("utf-8")
        except UnicodeDecodeError:
            return ["not valid UTF-8"], 0
    lines = text.removesuffix("\n").split("\n")
    found = []
    if lines[:2] != SETTINGS:
        found.append("the first two lines are not the import settings")
    if len(lines) < 3:
        found.append("no cards")
    if "\r" in text:
        found.append("contains carriage returns")
    seen = {}
    for number, line in enumerate(lines[2:], 3):
        fields = line.split("\t")
        if len(fields) != 2 or not all(f.strip() for f in fields):
            found.append(f"line {number}: needs a question, one tab and an answer")
        if line.startswith("#"):
            found.append(f"line {number}: Anki ignores lines that start with #")
        rest = line.replace("<br>", "")
        if re.search(r'[<>"]', rest) or re.search(r"&(?!(amp|lt|gt|quot|nbsp|#35);)", rest):
            found.append(f"line {number}: unescaped special character")
        if re.search(r"\$\$|\$[^$]*(\\[A-Za-z]|\^)[^$]*\$", line):
            found.append(f"line {number}: formula in $ signs, which Anki doesn't display as maths")
        for start, end in ((r"\(", r"\)"), (r"\[", r"\]")):
            if any(f.count(start) != f.count(end) for f in fields):
                found.append(f"line {number}: {start} and {end} don't match")
        question = " ".join(html.unescape(fields[0]).lower().split())
        if question in seen:
            found.append(f"line {number}: same question as line {seen[question]}")
        seen.setdefault(question, number)
    return found, len(lines) - 2


def main(paths):
    if not paths:
        sys.exit(__doc__)
    failed = False
    for path in paths:
        found, cards = problems(path)
        failed |= bool(found)
        print(f"{'FAIL' if found else 'OK'} {path} ({cards} cards)")
        for problem in found:
            print(f"  {problem}")
    sys.exit(failed)


if __name__ == "__main__":
    main(sys.argv[1:])
