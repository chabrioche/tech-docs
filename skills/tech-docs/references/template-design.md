# Design document

## Best for

A design document or an architecture document: how a thing is built and why this way. The structure, the
options that were compared, the budgets and the risks. For what the thing must do, with requirements that
can be checked, take `spec`. For a short proposal of a few pages, take `note`.

## Header

Give `number`, `revision`, `date`, `status` and `author`. `author` is the team that owns the design.
`status` says where the design is, such as `For review` or `Approved`. Leave out a key that the user did not give.

## Structure

1. Three labelled blocks before the first section: `**Context**`, one paragraph with the problem and why it
   is solved now; `**Goals**`, a list of what the design must reach, with values, and what is not a goal;
   `**Revision history**`, a table Version, Date, Change.
2. `## Requirements`: the requirements that the design covers, as a table with the section that covers each.
3. `## Architecture`: the parts, what each one does and how they talk. One figure when the user gives one.
4. `## Alternatives`: a table with one row per option, the values that compare them, and the decision.
   Then one paragraph with the reason of the choice.
5. One section per budget or per hard point: current, memory, time, cost. An equation, then a table.
6. `## Risks`: a table with a short name such as `R-01`, what can happen and what is done about it.
7. `## Open questions`: what is not decided yet.

## How to write

- Each goal has a value that a test can check: "an average current under 3.5 mA".
- Say why an option was refused, in the table: a reader will ask for it in a year.
- Show a budget with its equation and its numbers, not with "it fits".
- Refer to a requirement by its name, such as `REQ-15`, and do not write its text again in the sections.
- The last row of the revision history has the `revision` and the `date` of the header.

## Anti-patterns

- A design with one option only: the choice is not shown.
- The code told line by line. The document gives the structure, the code gives the detail.
- "Scalable", "robust", "simple", with no value.
- A requirement that no section covers.

## Check list

- [ ] `number`, `revision`, `date`, `status` and `author` are in the header
- [ ] Context, Goals and Revision history are before the first section
- [ ] The Alternatives table has the option that was chosen and those that were refused, with the reason
- [ ] Each budget has numbers
- [ ] The risks and the open questions are said

## Example

[example-design.md](../assets/example-design.md): The design of a sleep mode for the firmware of a fictional board. Copy it with `td.py new design FOLDER`.
