# Business requirements

What the tool must do. The reasons behind key choices are in the [decision records](adr/).

Status is one of: Planned, In progress, Done, Dropped. IDs are never reused.

| ID | Requirement | Milestone | Status |
|---|---|---|---|
| BR-1 | It works for anyone learning any subject by chatting with Claude. | All | In progress |
| BR-2 | Only genuine explanations of a concept become cards. Small talk and task requests don't. | 1 | Done |
| BR-3 | Each card makes sense without the conversation and tests one idea. | 1 | Done |
| BR-4 | Cards add no facts that weren't in the conversation. | 1 | Done |
| BR-5 | The file imports into Anki without manual fixing. | 1 | Done |
| BR-6 | When a file is saved, it is written at once, then summarized along with what was skipped. | 1 | Done |
| BR-7 | A deck has no duplicate or near-duplicate cards. | 2 | Done |
| BR-8 | Cards based on an uncertain answer are flagged, so the user doesn't memorize a mistake. | 2 | Done |
| BR-9 | The deck can be exported as a native Anki `.apkg` file. | Later | Planned |
| BR-10 | Cards carry topic tags, and the user can choose the deck name. | 3 | Done |
| BR-11 | Running the skill again on the same conversation updates existing cards and keeps review progress. | 3 | Done |
| BR-12 | Someone new can install and use the skill from the README alone. | 4 | In progress |
| BR-13 | The skill can make cloze (fill-in-the-blank) cards and cards with formatted code. | 5 | Planned |
| BR-14 | Cards can be added straight to Anki, with no file to import. | 3 | Done |
| BR-15 | Nothing in Anki changes without the user's approval. The skill never deletes cards or edits ones it didn't make. | 3 | Done |
| BR-16 | The skill works in other AI apps that support the Agent Skills standard, such as Gemini and Codex. | Later | Planned |

## Changes

- 2026-12-24: First version, BR-1 to BR-13.
- 2026-12-24: BR-2 to BR-6 done. Tested on two sample conversations, and both decks imported into Anki correctly.
- 2026-12-26: BR-7 and BR-8 done. Tested on the sample conversations in `tests/`.
- 2026-12-26: Added BR-14 and BR-15. BR-9 moved to later, and BR-6 now covers only saved files ([ADR 7](adr/0007-add-cards-through-ankiconnect.md), [ADR 8](adr/0008-ask-before-changing-anki.md)).
- 2026-12-26: BR-10, BR-11, BR-14 and BR-15 done. Tested with AnkiConnect in a separate Anki 25.09. BR-11 needs AnkiConnect: an imported file leaves existing cards as they are.
- 2026-12-26: BR-12 in progress. The README covers installing and using the skill ([ADR 9](adr/0009-install-by-cloning.md)). Its Claude Code steps were tested with a fresh copy and a separate Anki. Still to do before it is done: make the repository readable by others, since it is private, and try the upload to the Claude app.
- 2026-12-26: Added BR-16. It comes after BR-12, so that the installation steps are written once, for a public repository.
