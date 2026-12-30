# Integration manual

## Best for

An integration manual or a design-in guide: what an engineer needs to put a module, a board, a part or a
library in a system of their own. The reader designs a product. For the values of the part alone, take
`datasheet`. For the person who installs or uses the finished product, take `manual`.

## Header

`title` is the name of the thing to integrate and `subtitle` is the kind of guide, such as `Integration manual`.
Give `number`, `revision`, `date` and `status` when the user gives them. The cover page says "Integration
manual". For another name, add a `type` line, such as `type: Hardware design guide`.

## Structure

1. Two labelled blocks before the first section: `**Scope**`, one paragraph that says who reads the manual,
   what it covers and where the rest is; `**Before you start**`, a list of what the host must have.
2. One section per interface between the thing and the host, in the order of the design: supply,
   connections, start sequence, commands or calls, layout or build rules.
3. In a section: one sentence with the constraint, a table of values or pins, then the rules as a list.
4. `## Checks before production`: a table with one row per check, a short name such as `CHK-01` in the first
   column, the value expected, and two empty columns, Measured and Done, that the reader fills in.
5. A last section `## Troubleshooting`, with a table: what you see, likely cause, what to do.

Keep only the sections that have something to say.

## How to write

- Write each rule as an order with a value: "Route ANT as a line of 50 Ω, shorter than 15 mm."
- Say from which side a direction is seen: an output of the module is an input of the host.
- Give the times of a sequence, with a limit: "`READY` comes in less than 200 ms."
- Put a danger for the hardware before the rule, as a note: `> **Caution.** ...`
- Refer to the datasheet by its reference for a value that this manual does not repeat.
- A row with an empty last cell is printed taller, so that the reader can write in it.

## Anti-patterns

- The datasheet copied again: this manual says how to use the values, not what they are.
- "Follow good layout practice", with no distance and no value.
- A pin table that does not say what the host connects to each pin.
- A check that cannot be measured or seen.

## Check list

- [ ] Scope and Before you start are before the first section
- [ ] Each rule has a value
- [ ] Each direction says from which side it is seen
- [ ] Checks before production has one row per check, with its expected value
- [ ] The last section is Troubleshooting

## Example

[example-integration.md](../assets/example-integration.md): The integration manual of a fictional radio module. Copy it with `td.py new integration FOLDER`.
