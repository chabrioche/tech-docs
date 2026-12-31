# The Markdown that the tool reads

The tool reads a small Markdown, so that every document looks the same. What is not in this list is not read.

## The header

The file starts with `---`, then one `key: value` per line, then `---`. The keys are in the table of
[SKILL.md](../SKILL.md). A key that the tool does not know gives a warning.

## What is read

| You write | You get |
| --- | --- |
| `## Title` | A section. The tool adds its number |
| `### Title` | A subsection, numbered 1.1, 1.2 |
| `#### Title`, `##### Title`, `###### Title` | Three more levels of titles, numbered 1.1.1, 1.1.1.1 and 1.1.1.1.1 |
| A paragraph of lines, then an empty line | A paragraph |
| `**bold**`, `*italic*`, `` `code` ``, `[text](https://address)` | Bold, italic, code, a link |
| `**Label**` alone on its line | The label of a block, at the top of the first page |
| `- item` or `1. item` | A list. Two spaces before the mark make a second level |
| A table with `\|` and a `\| --- \|` line | A table |
| `Table: caption` just before a table | Its caption, with its number. A blank line after it is fine. A table with no caption has no number |
| `![caption](file.svg)` alone on its line | A figure, with its number and its caption |
| `$$ ... $$` on its own line | An equation, with its number |
| `$ ... $` in a sentence | Mathematics in the text |
| ```` ``` ```` before and after lines | A block of code |
| `> text` | A note in a box |
| `Pass` or `Fail` alone in a cell of a table | A result that stands out |
| `---` alone on its line, in the text | A new page |

## Short names

A short name is capital letters, a hyphen and a number, such as `TC-01`, `REQ-12` or `A-03`. It names a test
case, a requirement, a register or an action. A name is defined where it starts a row of a table or a title,
such as `### TC-01 Start time`. The tool follows the names and gives a warning in two cases:

- The same name starts two rows of one table.
- The text has a name such as `TC-09`, the document has other names that start with `TC-`, and none is `TC-09`.

A reference of another document, such as `DN-031`, gives no warning.

In a table, a short name always stays on one line, even in a narrow column.

## What is not read

- `# Title`: the title is the `title` key of the header.
- HTML tags. The tool stops with an error.
- An image from a web address. A figure is an SVG, PNG or JPEG file in `src`, next to the Markdown file.
- Footnotes, definition lists, task lists, a table inside a list, a third level of list.
- A `|` inside a cell of a table. Write the word "or", or put the mathematics in an equation.

## Mathematics

The equations are in LaTeX, drawn by KaTeX. Write the symbol of a quantity in italics, `$R$`, and its index
upright when it is a word: `$V_\text{DD}$`. Write a unit as text after a space: `$T$ = 23.5 °C`. Do not write
`\tag`: the tool numbers the equations.
