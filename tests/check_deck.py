#!/usr/bin/env python3
"""Check that decks made by the skill follow the file format in SKILL.md.

Usage: python3 tests/check_deck.py DECK.txt [DECK.txt ...]
"""
import html
import re
import sys

SETTINGS = [
    r"#separator:tab",
    r"#html:true",
    r"#deck:\S.*",
    r"#tags column:3",
    r"#if matches:keep current",
]
SKILL_TAG = "claude-flashcards"


def problems(path):
    with open(path, "rb") as f:
        try:
            text = f.read().decode("utf-8")
        except UnicodeDecodeError:
            return ["not valid UTF-8"], 0
    lines = text.removesuffix("\n").split("\n")
    found = []
    first = len(SETTINGS)
    if len(lines) < first or not all(map(re.fullmatch, SETTINGS, lines)):
        return ["the first five lines are not the import settings"], 0
    if len(lines) == first:
        found.append("no cards")
    if "\r" in text:
        found.append("contains carriage returns")
    seen = {}
    for number, line in enumerate(lines[first:], first + 1):
        fields = line.split("\t")
        if len(fields) != 3 or not all(f.strip() for f in fields):
            found.append(f"line {number}: needs a question, an answer and tags, separated by tabs")
        elif SKILL_TAG not in fields[2].split():
            found.append(f"line {number}: missing the {SKILL_TAG} tag")
        if line.startswith("#"):
            found.append(f"line {number}: Anki ignores lines that start with #")
        rest = line.replace("<br>", "")
        if re.search(r'[<>"]', rest) or re.search(r"&(?!(amp|lt|gt|quot|nbsp|#35);)", rest):
            found.append(f"line {number}: unescaped special character")
        question = " ".join(html.unescape(fields[0]).lower().split())
        if question in seen:
            found.append(f"line {number}: same question as line {seen[question]}")
        seen.setdefault(question, number)
    return found, len(lines) - first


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
