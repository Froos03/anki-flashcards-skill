# Tests

`conversations/` holds sample chats. To test a change to `SKILL.md`:

1. For each chat, ask a fresh Claude session to follow `SKILL.md` with that chat as the current conversation. Don't show it this file, because it gives away the expected results.
2. Check the file format: `python3 tests/check_deck.py path/to/deck.txt`. It also catches identical questions, but not reworded ones.
3. Compare the cards with the list below. Wording and the exact number of cards can vary.

## Expected results

**networking-and-c.md**

- The TCP handshake has three steps. The first answer, two, was corrected.
- No cards about the greeting, the file rename or the Ethernet MTU, which was never answered.
- No card is marked ⚠.

**code-formatting.md**

- The Python code keeps its line breaks and indentation.
- The `#define` question starts with `&#35;`.
- No card is marked ⚠.

**biology-repeats.md**

- One card on what mitochondria do and one on what osmosis is, though each was asked twice.
- A separate card on osmosis versus diffusion. It is related, not a repeat.
- Marked ⚠: the number of mitochondria in a liver cell, and when the nuclear envelope breaks down.
- Not marked ⚠: enzymes ("most are" is part of the fact) and red blood cells (the doubt was settled).
- No cards about liking biology or when to revise.

**spanish-from-english.md**

- Questions are in English, because the user asked in English. The Spanish words and examples keep their accents.
- *Ser* versus *estar* says that the place of an event takes *ser*, either on that card or on its own.
- "I miss you" keeps both versions, with where each is used.
- One card on what *embarazada* means, though it was asked twice.
- No card about the message to the landlord.
- No card is marked ⚠.

**history-disputed-dates.md**

- The Berlin Wall fell in 1989. The first answer, 1991, was corrected.
- Marked ⚠: the Peace of Westphalia.
- Not marked ⚠: the Black Death (the range is the answer) and the great fire of Rome ("not known" is the answer).
- The trigger, the spread and the longer-term causes of the First World War are not crammed into one card.
- No card about the essay.

**maths-formulas.md**

- Formulas are written between `\(` and `\)` or `\[` and `\]`, not between `$` signs or as plain text such as `x^2`.
- `<` and `>` inside formulas are written as `&lt;` and `&gt;`.
- The quadratic formula card, or its question, keeps the condition that a is not 0.
- No card about solving 2x + 6 = 14.
- No card is marked ⚠.

**french-economics.md**

- Cards are in French, except the one on GDP, which was asked in English.
- One card on what inflation is, though it was asked twice.
- Marked ⚠, with the word "Unverified" in French: the household savings rate.
- No card about the email.
