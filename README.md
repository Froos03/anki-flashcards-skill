# Anki Flashcards Skill

A [Claude skill](https://code.claude.com/docs/en/skills) that turns what you learned in a chat into [Anki](https://apps.ankiweb.net) flashcards. Ask Claude your questions as usual, then say "make flashcards from this chat".

- It keeps real questions and answers, and skips small talk and tasks.
- It merges questions you asked twice, and marks answers that were left in doubt with ⚠.
- It shows you the cards before anything in Anki changes. It never deletes cards or edits ones it didn't make.
- Run it again later and it updates its earlier cards, keeping your review progress.

## Example

A shortened real run:

> **You:** what is osmosis?
>
> **Claude:** Osmosis is the net movement of water across a semipermeable membrane […]
>
> **You:** roughly how many mitochondria does a liver cell have?
>
> **Claude:** Roughly 1,000 to 2,000 per liver cell […]
>
> **You:** make flashcards from this chat, in my Biology deck
>
> **Claude:** Nothing has been added yet. These are the cards I'd add to **Biology**:
>
> 1. **What is osmosis?** The net movement of water across a semipermeable membrane […]
> 2. **Roughly how many mitochondria does a liver cell have?** About 1,000 to 2,000. […]
>
> Shall I create the deck and add these, or would you like any changes first?
>
> **You:** yes, add them

In a later chat, the user said their textbook gives 500 to 4,000 mitochondria, and ran the skill again. It offered to update that card instead of adding a second one:

> - **Old answer:** About 1,000 to 2,000. […]
> - **New answer:** About 500 to 4,000. […]

## Install

You need Anki 2.1.54 or later and [Claude Code](https://code.claude.com/docs/en/overview). To use the Claude app instead, see [below](#use-it-in-the-claude-app).

1. **Add the skill.** With [Git](https://git-scm.com) installed, run this in a terminal (on Windows, in PowerShell):

   ```
   git clone https://github.com/Froos03/anki-flashcards-skill.git "$HOME/.claude/skills/anki-flashcards"
   ```

2. **Connect Anki.** In Anki, choose **Tools > Add-ons > Get Add-ons**, enter the code `2055492159` and restart Anki. This installs [AnkiConnect](https://ankiweb.net/shared/info/2055492159), which lets programs on your computer, including Claude Code, read and change your cards while Anki is open.

   You can skip this step. The skill then saves a text file for you to import.

3. **Check it.** Start Claude Code and type `/anki-flashcards`. The skill should appear in the list.

To update the skill later:

```
git -C "$HOME/.claude/skills/anki-flashcards" pull
```

To remove it, delete the `anki-flashcards` folder. Your cards stay in Anki.

## Use

Open Anki, then ask in the same chat you learned in:

- "make flashcards from this chat", or `/anki-flashcards`
- "only the part about TCP"
- "put them in my Biology deck"
- "save them as a file instead"

Claude Code may ask for permission to run a command. That is how the skill talks to Anki.

Cards go to the `Claude Flashcards` deck unless you name another. Each one is tagged `claude-flashcards`, plus its topic. Keep the `claude-flashcards` tag, because the skill uses it to find its own cards.

A card marked `⚠ Unverified` has an answer the chat never settled. Check it, then edit the card in Anki, or settle it in a chat and run the skill again.

### Import a text file

If the skill saved a file, choose **File > Import** in Anki and select it. Check that the fields map to Front, Back and Tags and that existing notes are kept, then import.

### Use it in the Claude app

The Claude app can't reach Anki on your computer, so there the skill gives you a file to import.

1. After step 1 above, make a ZIP file of the skill:

   ```
   git -C "$HOME/.claude/skills/anki-flashcards" archive --prefix=anki-flashcards/ -o "$HOME/anki-flashcards.zip" HEAD SKILL.md
   ```

2. Upload `anki-flashcards.zip` from your home folder, as described in [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## If something goes wrong

| Problem | What to do |
|---|---|
| `/anki-flashcards` isn't listed | Check that `.claude/skills/anki-flashcards/SKILL.md` exists in your home folder, then restart Claude Code. |
| You get a file although Anki is open | Open `http://127.0.0.1:8765` in a browser. If it doesn't mention AnkiConnect, repeat step 2 of the installation. If it does, check that no `apiKey` is set in the add-on's settings, because the skill doesn't support one. |
| The skill added a card twice | Check that the first card still has the `claude-flashcards` tag. Cards imported from files can also repeat if they were reworded. |

## Milestones

1. Basic extraction: a SKILL.md that scans the conversation and outputs genuine question and answer exchanges as a tab separated file.
2. Better filtering: skip small talk and filler and remove duplicate or near duplicate questions. Flag cards based on uncertain answers.
3. Straight into Anki: add cards through the AnkiConnect add-on after the user approves them, with topic tags and a chosen deck. Running the skill again updates cards instead of duplicating them. The text file stays as the fallback.
4. Polish: add a usage example and make the skill easy for someone else to install and use.
5. More card types: support cloze (fill in the blank) cards and formatted code.

Maybe later: export a native apkg file, for sharing decks or adding images and audio.

Work through them in order. Do not start the next one until the current one works and you understand why.

## Project records

- [Business requirements](docs/requirements.md): what the tool must do, and the status of each requirement.
- [Decision records](docs/adr/): why it works the way it does.
