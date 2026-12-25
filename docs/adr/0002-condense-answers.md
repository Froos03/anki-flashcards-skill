# 2. Condense answers instead of copying them

- Status: Accepted
- Date: 2026-12-24
- Requirements: BR-3, BR-4

## Context

Answers in a chat often run to several paragraphs, and questions often depend on earlier messages. Copied as they are, they make cards that are hard to review.

## Decision

Rewrite each question to stand alone and condense each answer to its key point. An exchange with several ideas becomes several cards. Cards may use only what the conversation says.

We considered copying the text verbatim (faithful, but too long) and always making one card per exchange (predictable, but it crams several ideas into one card).

## Consequences

- Cards are short and quick to review.
- Condensing can change the meaning. BR-4 and the summary shown after each run limit that risk but don't remove it.
- Two runs may word the same card differently, which makes BR-7 and BR-11 harder.
