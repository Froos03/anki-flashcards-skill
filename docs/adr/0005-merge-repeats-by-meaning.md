# 5. Merge repeated questions by meaning, within one deck

- Status: Accepted
- Date: 2026-12-26
- Requirements: BR-7

## Context

People ask the same thing again in different words, so comparing text misses most repeats. Merging too eagerly would lose cards that are related but different.

## Decision

Claude compares cards by meaning. Two cards are repeats if anyone who can answer one can answer the other. One card is kept, with the clearest question and the most complete answer.

This covers one deck only. We considered a script that measures text similarity (repeatable, but it can't judge meaning and adds a dependency).

## Consequences

- Reworded repeats are caught, and related cards stay separate.
- It relies on judgement, so results can vary between runs. The summary lists what was merged.
- Repeats across separate decks are not caught. BR-11 covers running the skill again on the same conversation.
