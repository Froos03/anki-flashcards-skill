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
