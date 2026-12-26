# 7. Write formulas as MathJax

- Status: Accepted
- Date: 2026-12-26
- Requirements: BR-1, BR-5

## Context

Chats about maths usually contain formulas as LaTeX between `$` signs, which Anki shows as plain text. `SKILL.md` had no rule for formulas, so the result varied: in tests, some models converted them to MathJax and a smaller one wrote plain text such as `x^n`.

## Decision

Write formulas as LaTeX between `\(` and `\)`, or `\[` and `\]` for a formula on its own line. Anki [displays these with its built-in MathJax](https://docs.ankiweb.net/math.html).

We considered plain text with Unicode symbols (readable in the file, but fractions and roots become hard to read) and Anki's `[latex]` tags (they need LaTeX installed on the computer).

## Consequences

- Formulas display properly without installing anything.
- They are harder to read in the text file itself. The summary lists the cards for reading.
- `tests/check_deck.py` reports formulas left between `$` signs, but can't detect ones written as plain text.
