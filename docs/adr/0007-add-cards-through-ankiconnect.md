# 7. Add cards through AnkiConnect, with the text file as fallback

- Status: Accepted
- Date: 2026-12-26
- Requirements: BR-10, BR-11, BR-14

## Context

Milestone 3 was going to export `.apkg` files with the genanki Python library. That saves a few clicks, but the user still has to import every file, and tags, decks and updates don't need it.

## Decision

Add cards straight to Anki through [AnkiConnect](https://github.com/FooSoft/anki-connect), an add-on that accepts requests from programs on the same computer. When it isn't available, save the text file from [ADR 4](0004-tab-separated-text-first.md), now with a deck, tags and a setting that stops the import from overwriting existing cards. By default, Anki replaces the answer of any card with the same question, including the user's own.

- Claude sends the requests with `curl`, so the skill needs no Python.
- It uses version 6 of the API. A newer one exists, but version 6 is still supported and also works with older copies of the add-on.
- Every card gets the `claude-flashcards` tag. On a later run, Claude finds these cards and matches them by meaning. We considered an ID per conversation, but Claude has no dependable one, and matching by tag also catches repeats across chats.

`.apkg` export moves to "maybe later" (BR-9), for sharing decks or adding images and audio.

## Consequences

- There is nothing to import, and updated cards keep their review progress.
- The user must install the add-on and keep Anki open.
- Any program on the user's computer can also reach AnkiConnect while it runs.
- Matching relies on judgement, and removing the tag from a card hides it from the skill.
- The user's own cards are only recognized when the question is identical, because Claude compares meaning only with its own cards.
- The text file can't recognize reworded cards or update existing ones.
