# Anki Flashcards Skill

A Claude Skill that turns a conversation of real questions and answers into an Anki importable flashcard deck.

## Milestones

1. Basic extraction: a SKILL.md that scans the conversation and outputs genuine question and answer exchanges as a tab separated file.
2. Better filtering: skip small talk and filler and remove duplicate or near duplicate questions. Flag cards based on uncertain answers.
3. Native Anki export: output an apkg file directly using the genanki Python library instead of a plain text file. Add topic tags, a chosen deck name and stable card IDs, so running the skill again updates cards instead of duplicating them.
4. Polish: add a usage example and make the skill easy for someone else to install and use.
5. More card types: support cloze (fill in the blank) cards and formatted code.

Work through them in order. Do not start the next one until the current one works and you understand why.

## Project records

- [Business requirements](docs/requirements.md): what the tool must do, and the status of each requirement.
- [Decision records](docs/adr/): why it works the way it does.
