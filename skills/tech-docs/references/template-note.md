# Technical note

## Best for

A short note: a proposal, an analysis, a decision to review. A few pages that one person writes and a team reads.

## Header

Give `number`, `author`, `to`, `date` and `status`: they make the head of the memo. `author` is who writes and `to` is who reads.

## Structure

1. Two labelled blocks before the first section: `**Summary**`, one paragraph with the problem, the proposal
   and its cost; `**Decisions**`, a list of what the reader must accept or refuse.
2. One section per part of the reasoning, in the order a reader needs: what exists, what changes, why it holds.
3. A last section for the risks, the release or the next steps.

## How to write

- A reader who stops after the summary knows what is asked.
- Each line of Decisions is one decision, with its value: "Three retries, with a wait that doubles from 2 s".
- Show the reasoning with numbers: an equation, then a table of values.
- Keep it short. More than six pages is a specification.

## Anti-patterns

- A summary that only announces the plan of the note.
- A decision hidden in the middle of a section.
- A status that does not say what is expected, such as "Draft". Prefer "Proposal, for review".

## Check list

- [ ] `author`, `to`, `date` and `status` are in the header
- [ ] Summary and Decisions are before the first section
- [ ] Every decision has a value and is argued in a section

## Example

[example-note.md](../assets/example-note.md): A fictional design note about reminders by SMS for a library. Copy it with `td.py new note FILE.md`.
