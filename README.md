# Anki Flashcards Skill

A Claude Skill that turns a conversation of real questions and answers into an Anki importable flashcard deck.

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
