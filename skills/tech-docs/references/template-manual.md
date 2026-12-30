# User guide

## Best for

A user guide, an installation guide or a procedure: steps that somebody follows with the product in front of them.

## Header

`title` is the name of the product and `subtitle` is the kind of guide. Give `number`, `revision` and `date` when you know them.
The cover page says "User guide". For another kind of guide, add a `type` line, such as `type: Installation guide`.

## Structure

1. Labelled blocks before the first section: `**Before you start**`, a list of what to know or to do first,
   safety included; then `**In the box**` or `**You need**`, a list.
2. One section per task, in the order of the work: mount, connect, switch on, use. The tool makes the table of
   contents from these titles.
3. In a section: one sentence that says the goal, a figure, then the steps as a numbered list.
4. A last section `## Troubleshooting`, with a table: what you see, likely cause, what to do.

## How to write

- One action per step, and it starts with a verb: "Plug the cable into J1."
- Say what the reader sees when the step worked: "The green LED comes on in less than 1 s."
- Put a danger before the step, as a note: `> **Caution.** Switch the supply off first.`
- Use the words that are on the product: the name of a connector, of a button, of a menu.

## Anti-patterns

- Two actions in one step.
- A warning after the step that it is about.
- "Simply", "just", "easily": they help nobody.
- A step that the reader cannot check.

## Check list

- [ ] Before you start is before the first section
- [ ] Each section is one task, and its title starts with a verb
- [ ] Each step is one action
- [ ] The last section is Troubleshooting

## Example

[example-manual.md](../assets/example-manual.md): The installation guide of a fictional sensor board. Copy it with `td.py new manual FOLDER`.
