# 6. Flag uncertain answers on the card itself

- Status: Accepted
- Date: 2026-12-26
- Requirements: BR-8

## Context

Some answers in a chat are guesses or were disputed. Memorizing them as facts is harmful, but leaving them out silently loses something the user wanted to learn.

## Decision

Keep the card and start its answer with `⚠ Unverified:`. The summary also lists these cards. Only doubt left open in the conversation counts.

We considered mentioning them only in the summary (forgotten once the deck is imported) and leaving them out (loses the question).

## Consequences

- The warning is seen at every review.
- After checking the answer, the user removes the marker by hand in Anki.
- Milestone 3 could add a tag as well, so these cards are easy to find (BR-10).
