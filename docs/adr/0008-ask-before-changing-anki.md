# 8. Ask before changing anything in Anki

- Status: Accepted
- Date: 2026-12-26
- Requirements: BR-15
- Supersedes [ADR 3](0003-write-then-summarize.md) for cards added straight to Anki

## Context

ADR 3 writes the file first, because the user still looks at the cards before importing them. With AnkiConnect that step is gone, and a mistake would land among cards the user is studying.

## Decision

Show new cards, updates and cards already there, then wait for a yes. Never delete cards, and never change one without the `claude-flashcards` tag.

Saving a text file still needs no approval.

## Consequences

- Making a deck takes one extra reply.
- The user sees the old and new answer before a card changes.
- Removing unwanted cards stays a manual job in Anki.
