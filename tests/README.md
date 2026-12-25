# Tests

`conversations/` holds sample chats. To test a change to `SKILL.md`, ask a fresh Claude session to follow it with one of them as the current conversation. Don't show it this file, because it gives away the expected results. Wording and the exact number of cards can vary.

## Text file

Run these while nothing answers on port 8765, so that the skill saves a file. Check each file with `python3 tests/check_deck.py path/to/deck.txt`. It also catches identical questions, but not reworded ones. Then compare the cards with this list.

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

## AnkiConnect

Use a separate Anki, so that your own cards aren't involved. Your own Anki can stay open unless AnkiConnect is installed in it, because both would use the same port. If it is, set another `webBindPort` in the test copy's `addons21/2055492159/config.json`, and test with a copy of `SKILL.md` that uses that port.

1. Install Anki in a virtual environment: `pip install aqt pyqt6 pyqt6-webengine`.
2. Download AnkiConnect (add-on `2055492159`) and unpack it into `FOLDER/addons21/2055492159`.
3. Start it with `python tests/isolated_anki.py FOLDER`. It opens no window.
4. Confirm that the `getActiveProfile` action returns `Skill test` before every run.

Then test in this order:

1. **Add:** run `biology-repeats.md` and approve. The cards arrive with the deck and tags, and match the list above.
2. **Refuse:** run `code-formatting.md` and say no. Nothing in Anki changes.
3. **Update:** answer the nuclear envelope card in Anki so that it has review progress, and add your own untagged card "What is DNA?". Run `biology-followup.md` and approve.
   - Ribosomes: a new card.
   - Nuclear envelope: updated to prometaphase, without the ⚠, keeping its review progress.
   - Mitochondria: already there, not changed.
   - DNA: your own card is not changed, and the skill mentions it.
4. **Re-run:** run `biology-repeats.md` again. Nothing is added or updated, and the nuclear envelope card still says prometaphase.
5. **Fallback:** stop Anki and run any chat. The skill saves a text file.

## README

After changing the installation steps, run them with another folder in place of `$HOME`, and check that:

- the clone has `SKILL.md` at `.claude/skills/anki-flashcards/`
- the ZIP file holds only `anki-flashcards/SKILL.md`
- a fresh Claude session with that copy in its project's `.claude/skills/` runs `/anki-flashcards`
