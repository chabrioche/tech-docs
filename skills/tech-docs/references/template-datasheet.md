# Datasheet

## Best for

A part, a module or a product that somebody will choose, connect and use. One document for one part.

## Header

`title` is the part number and `subtitle` says what the part is in one line. Give `number`, `revision`, `date` and `status` when the user gives them.

## Structure

1. Two labelled blocks before the first section: `**Features**`, a list of 6 to 10 short lines with numbers, and
   `**Description**`, one paragraph of 3 to 5 sentences. They sit side by side on the first page.
2. `## Description`: how the part works, with a block diagram.
3. `## Pins`: a figure of the pins and a table with one row per pin.
4. `## Electrical characteristics`: a table with the columns Parameter, Symbol, Condition, Min, Typ, Max, Unit.
5. Then what the part needs: registers, timing, a typical application, the package, ordering information.

## How to write

- Every line of Features has a number and a unit: "Supply from 1.8 V to 3.6 V", not "Low voltage".
- A characteristic has its condition. Write the general conditions once, in the caption of the table.
- Leave a cell empty when the value does not exist. Do not write "N/A" or a guess.
- Name a pin as it is on the part, and say "active low" in words.

## Anti-patterns

- A paragraph of marketing in the description.
- A table of characteristics without units or without conditions.
- A value that the user did not give. Ask, or leave the row out.
- A long text where a table or a figure says it better.

## Check list

- [ ] `title` is the part number, `subtitle` is one line
- [ ] Features and Description are before the first section
- [ ] Every value has a unit, every characteristic has a condition
- [ ] The pins in the table are the pins in the figure

## Example

[example-datasheet.md](../assets/example-datasheet.md): The TH-12, a fictional temperature sensor with an SPI bus. Copy it with `td.py new datasheet FOLDER`.
