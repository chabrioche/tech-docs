# Article

## Best for

A lesson, a scientific report, a revision sheet, a worksheet: a text with equations that a reader follows from start to end.

## Header

`title` is the subject. `subtitle` is the course, the series or the field. `author` and `date` go on the cover page.

## Structure

1. One labelled block before the first section: `**Summary**`, one paragraph with the results that the reader
   will know at the end.
2. Sections in the order of the reasoning. A statement, then its figure, then its equations, then an example
   with numbers.
3. A last section of exercises or of conclusions.

## How to write

- Define each symbol where it first appears: "with $\omega = 2\pi f$".
- One equation per line of reasoning, each on its own line, so that it gets a number.
- After an equation, give a worked example with the values of the figure.
- Start a statement with its kind in bold: `**Theorem (Pythagoras).**`, `**Definition.**`, `**Example.**`.

## Anti-patterns

- A symbol that is used before it is defined.
- A result with more significant figures than the data.
- A figure that the text never mentions.

## Check list

- [ ] Summary is before the first section
- [ ] Every symbol is defined
- [ ] Every figure and equation is used in the text
- [ ] The examples have the values of the figures

## Example

[example-article.md](../assets/example-article.md): A fictional lesson on the first-order RC high-pass filter. Copy it with `td.py new article FILE.md`.
