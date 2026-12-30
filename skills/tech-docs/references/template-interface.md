# Interface control document

## Best for

An interface control document, or ICD: the contract between two systems, two boards or two teams. The
connector, the signals, the frames, the registers, the times and the errors, so that each side builds alone
and the two parts work together. Also for the description of a protocol or of a register map.

## Header

Give `number`, `revision`, `date`, `status` and `author`: they make the title block of the first page.
`author` is who owns the document. Leave out a key that the user did not give.

## Structure

1. Three labelled blocks before the first section: `**Purpose**`, one paragraph that says which link the
   document fixes; `**Parties**`, a list with one line per side, its name in bold, its role and its owner;
   `**Revision history**`, a table Version, Date, Change.
2. `## Physical link`: the cable, the connector and its pins, as a table.
3. `## Line settings` or `## Protocol`: the speed, the frame, the addresses, as a table Setting, Value.
4. `## Messages` or `## Registers`: one row per message, signal or register, with a short name such as
   `HR-01` in the first column, its address, its direction or access, its range and its default.
5. `## Timing`: each time with its value and the side that keeps it.
6. `## Errors`: each error, what it means and what each side does.
7. `## Open points`: what is not agreed yet, with an owner and a date.

Keep only the sections that have something to say, in this order.

## How to write

- Each value is written once. The text refers to it by its name, such as `HR-01`, or by its table.
- Each row says which side sends, writes or keeps: an interface has two ends.
- Give the unit and the scale of each value: "steps of 0.1 °C, the value 280 is 28.0 °C".
- Say what happens out of the range and after a time-out. The errors are part of the contract.
- The last row of the revision history has the `revision` and the `date` of the header.
- The first column of a table is printed in bold: put the name of the row in it.

## Anti-patterns

- How one side is built inside: that is a design document.
- "Standard RS-485" or "as usual", with no setting.
- A register with no range, or a time with no side that keeps it.
- Two tables that give the same value.

## Check list

- [ ] `number`, `revision`, `date`, `status` and `author` are in the header
- [ ] Purpose, Parties and Revision history are before the first section
- [ ] Each message or register has a name, a direction or an access, a range and a unit
- [ ] Each time says which side keeps it
- [ ] The errors and the time-outs are said

## Example

[example-interface.md](../assets/example-interface.md): The Modbus link between a fictional greenhouse controller and its supervisor. Copy it with `td.py new interface FOLDER`.
