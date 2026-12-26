# Business requirements

What the tool must do. The reasons behind key choices are in the [decision records](adr/).

Status is one of: Planned, In progress, Done, Dropped. IDs are never reused.

| ID | Requirement | Milestone | Status |
|---|---|---|---|
| BR-1 | It works for anyone learning any subject by chatting with Claude. | All | Done |
| BR-2 | Only genuine explanations of a concept become cards. Small talk and task requests don't. | 1 | Done |
| BR-3 | Each card makes sense without the conversation and tests one idea. | 1 | Done |
| BR-4 | Cards add no facts that weren't in the conversation. | 1 | Done |
| BR-5 | The file imports into Anki without manual fixing. | 1 | Done |
| BR-6 | The deck is written at once, then summarized along with what was skipped. | 1 | Done |
| BR-7 | A deck has no duplicate or near-duplicate cards. | 2 | Done |
| BR-8 | Cards based on an uncertain answer are flagged, so the user doesn't memorize a mistake. | 2 | Done |
| BR-9 | The deck can be exported as a native Anki `.apkg` file. | 3 | Planned |
| BR-10 | Cards carry topic tags, and the user can choose the deck name. | 3 | Planned |
| BR-11 | Running the skill again on the same conversation updates existing cards and keeps review progress. | 3 | Planned |
| BR-12 | Someone new can install and use the skill from the README alone. | 4 | Planned |
| BR-13 | The skill can make cloze (fill-in-the-blank) cards and cards with formatted code. | 5 | Planned |

## Changes

- 2026-12-24: First version, BR-1 to BR-13.
- 2026-12-24: BR-2 to BR-6 done. Tested on two sample conversations, and both decks imported into Anki correctly.
- 2026-12-26: BR-7 and BR-8 done. Tested on the sample conversations in `tests/`.
- 2026-12-26: BR-1 done. Tested on added conversations about Spanish, history, maths and economics (in French), as well as the earlier ones. The maths one showed that formulas needed a rule ([ADR 7](adr/0007-write-formulas-as-mathjax.md)).
