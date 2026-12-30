# Specification

## Best for

A specification or a requirement document that a team reviews and keeps up to date: what a thing must do,
with values that can be checked. For how it is built and why, with the options that were compared, take `design`.

## Header

Give `number`, `revision`, `date`, `status` and `author`: they make the title block of the first page. `author` is the team that owns the document. Leave out a key that the user did not give: do not invent it.

## Structure

1. Labelled blocks before the first section: `**Purpose**`, one paragraph that says what the document covers;
   `**Key points**`, a list of the decisions and limits; `**Revision history**`, a table Version, Date, Change.
2. `## Principle` or `## Scope`: the idea, with the quantities that the rest uses.
3. One section per part of the design: structure, memory, states, interfaces. One figure per section when it helps.
4. A section for the tests or the open points, at the end.

## How to write

- The last row of the revision history has the `revision` and the `date` of the header.
- Give each requirement or decision one sentence that can be checked: a value, a limit, a state.
- Name a thing once and keep the name: the same register, signal or state has one spelling.
- Refer to a figure or a table by its number, before it appears.

## Anti-patterns

- A purpose that repeats the title.
- "Should", "fast", "robust" with no value.
- A revision history that does not match the header.
- A section with no decision and no fact.

## Check list

- [ ] `number`, `revision`, `date`, `status` and `author` are in the header
- [ ] Purpose and Revision history are before the first section
- [ ] The last revision is the one of the header
- [ ] Every requirement can be checked

## Example

[example-spec.md](../assets/example-spec.md): The firmware design of a fictional thermostat for a greenhouse window. Copy it with `td.py new spec FOLDER`.
