---
name: tech-docs
description: Turns a technical document written in Markdown into a clean PDF with a cover page, from a template. Use it every time the user asks for a technical document as a PDF, or for a document to send or to print, such as a datasheet, a specification, a design document, an interface control document, an integration manual, a technical note, a user guide, a test plan, a test report, an incident report, a release note, a lesson or an article. Use it also to put the logo, the colour and the fonts of a company on such a document. Use it instead of HTML, LaTeX or a Word file written from an empty file. Not for a README or a page that stays in Markdown, not for slides, and not for a diagram alone, which is the job of the tech-schematics skill.
---

# Tech docs

From Markdown to PDF, and nothing else. You write the document in Markdown, from the example of a template. The
tool makes the PDF: the cover page, the page headers, the numbers of the sections, figures, tables and equations.

Do not start from an empty file. Do not write HTML, CSS or LaTeX. Copy the example of the right template, and
replace its text.

**The tool.** `scripts/td.py`, in the folder of this skill. It needs Python 3.8 or later, and Chrome, Chromium or
Edge on the machine to write the PDF. It installs nothing. Below, `td.py` means
`python3 <folder of this skill>/scripts/td.py`.

## 1. Choose the template

| The user wants | Template | Read | Cover page |
| --- | --- | --- | --- |
| The datasheet of a part, a module or a product | `datasheet` | [template-datasheet.md](references/template-datasheet.md) | `band` |
| A specification or a requirement document, with its revisions | `spec` | [template-spec.md](references/template-spec.md) | `classic` |
| A technical note, a proposal or a decision to review | `note` | [template-note.md](references/template-note.md) | `bottom` |
| A lesson, a scientific report, a sheet of mathematics or physics | `article` | [template-article.md](references/template-article.md) | `centered` |
| A user guide or an installation guide, with steps to follow | `manual` | [template-manual.md](references/template-manual.md) | `bottom` |
| A test report or a measurement report, with a result | `report` | [template-report.md](references/template-report.md) | `classic` |
| A release note or a change log of a version | `release` | [template-release.md](references/template-release.md) | `band` |
| An integration manual, to put a module, a board or a library in a system | `integration` | [template-integration.md](references/template-integration.md) | `band` |
| An interface control document: signals, frames and registers between two sides | `interface` | [template-interface.md](references/template-interface.md) | `classic` |
| A test plan or a test procedure, with test cases to fill in | `plan` | [template-plan.md](references/template-plan.md) | `classic` |
| An incident report, a post-mortem or a root cause analysis | `incident` | [template-incident.md](references/template-incident.md) | `classic` |
| A design document: the architecture, the options compared and the reasons | `design` | [template-design.md](references/template-design.md) | `bottom` |

Read the reference of the template before you write. If no template fits, take `note` for a short document and `spec` for a long one.

## 2. Make the folder of the document

```sh
td.py new datasheet docs/th12
```

The folder is a path from the folder where you run the command. Each document has its own folder, with the name of the document. The PDF is at its root, and everything that makes it is in `src`:

```text
docs/th12/
  th12.pdf          the PDF, written by the tool
  src/
    th12.md         the document, with the complete example of the template
    pinout.svg      its figures
```

Keep the structure of the example: the header, the labelled blocks at the top, then the sections.

## 3. Write the document

The file starts with a header between two `---` lines. One `key: value` per line.

| Key | What it is | Needed |
| --- | --- | --- |
| `template` | The name of a template of step 1, such as `datasheet` | Yes |
| `title` | The name of the document, in large letters on the cover page | Yes |
| `subtitle` | One line under the title | No |
| `number` | The reference of the document, such as `TH-12` or `DN-031` | No |
| `revision`, `date`, `status` | Shown on the cover page and in the page headers | No |
| `author`, `to` | Who writes, who reads | No |
| `cover` | `band`, `bottom`, `centered`, `classic` or `none`, to change the cover page of the template. See [covers.md](references/covers.md) | No |
| `lang` | `en` or `fr`, for the fixed words such as "Page 2 of 6". The default is `en` | No |
| Any setting | `color`, `tables`, `watermark` and the others of step 5, for this document only | No |

Then the text, in plain Markdown. The rules that differ from what you may know:

- **No `# Title` line.** The title is in the header. Sections start with `##`, and subsections with `###`.
  Titles go five levels deep, from `##` to `######`: 1, 1.1, 1.1.1, 1.1.1.1 and 1.1.1.1.1.
- **No numbers by hand.** Write `## Pins`, not `## 2. Pins`. The tool numbers the sections, the figures, the
  tables and the equations. Refer to them in the text as "figure 1", "table 2", "equation (3)", in their order.
- **A labelled block** is a line with one bold label alone, such as `**Features**`, then its text. The blocks
  before the first `##` make the top of the first page.
- **A figure** is an image alone on its line. Its caption is the text between the square brackets:
  `![Block diagram. The measurement goes from left to right.](block-diagram.svg)`. The file is in `src`, next to the Markdown file.
- **A table** is a Markdown table. Its caption is a line `Table: Function of each pin.` just before it.
- **An equation** is `$$ ... $$` on its own line, and `$ ... $` in a sentence, in LaTeX. Do not write `\tag`.
- **A note** is a line that starts with `>`.

[markdown.md](references/markdown.md) has the complete list, with what the tool does not read.

## 4. Figures

This skill does not draw, and it holds no figure. A figure is a file that the user gives, or that another
skill makes, such as `tech-schematics`: an SVG, PNG or JPEG file in `src`, next to the Markdown file. Do not draw a figure in
ASCII or in Mermaid. With no figure, write the document without one.

## 5. Settings and the brand of a company

With no setting, the document is sober: black, white and gray. The user controls the rest with settings.

| The user wants to change | Setting |
| --- | --- |
| The logo, the name, the colour | `logo`, `logo_size`, `name`, `color` |
| The fonts and the text | `font_title`, `font_text`, `text_size`, `justify` |
| The page | `paper`, `margin`, `cover`, `watermark` |
| The top and the bottom of each page | `header_left`, `header_right`, `footer_left`, `footer_right`, `confidentiality`, `footer` |
| The titles and the tables | `type`, `numbering`, `contents`, `contents_depth`, `new_page`, `tables` |

A setting goes in one of two places. For one document, add a line to its header, such as `tables: lines`. For
every document of a company, put it in `brand.json`, in the folder of the documents or in a folder above it:

```sh
td.py brand --name "Tramontane" --logo logo.svg --color "#fa500f"
```

Read [settings.md](references/settings.md) for the values of each setting, and [brand.md](references/brand.md)
for the brand. Change only what the user asks for. If the user asks for the brand of a company and there is no
`brand.json`, ask for the name, the logo file and the colour: do not invent them.

## 6. Make the PDF

```sh
td.py pdf docs/th12
```

The tool checks the document first. Each fault is one line, with the line of the document and how to repair it:

```text
error: line 14: no file pinout.svg for this figure
no PDF: correct the 1 error(s) above, then run the command again
```

Correct every `error` and run the command again, until it says `wrote docs/th12/th12.pdf`. A `warning` does not
stop the PDF: read it, and correct it if it is right. Then give the PDF to the user, and keep the folder: its
`src` is what makes the document again.

The tool writes the title, the author, the reference, the revision and its own version in the properties of the
PDF. You have nothing to do for this.

If the tool says `no browser found`, do not try another way to make a PDF. Give the Markdown file to the user,
and say that the PDF needs Chrome, Chromium or Edge on the machine.

## Change a document that exists

Do not start again, and never change the PDF itself. The PDF is made from `src`.

1. Find the folder of the document, and open `src/<name>.md`. `td.py status <folder>` says if its PDF is up to
   date with its sources.
2. Change only what the user asks for. Keep the rest of the text as it is.
3. If the header has `revision` or `date`, update them. A `spec` has a revision history: add a row.
4. Run `td.py pdf` on the folder again. The numbers and the table of contents follow.

The brand comes back on its own: the tool reads `brand.json` again. It also keeps a copy of the brand in
`src/brand`, and uses it when the folder was moved or sent alone. To change the brand, change `brand.json`,
then run `td.py pdf` on each document.

## Rules for every document

- The text of the example is fictional. Replace all of it: the tool refuses a paragraph that is still the example.
- Write what you know. Do not invent a value, a part number, a result or a claim to fill a table or a section.
  Ask the user, or leave the row or the key out. A section of the template with nothing to say is left out.
- One idea per section, short paragraphs, and a table when values have the same shape.
- Quantities have a value, a space and a unit: `3.3 V`, `10 kΩ`, `−40 °C`.
- Do not write HTML in the document, and do not change the files of this skill.

## Check list

- [ ] The header has `template` and `title`, and the keys that the reference of the template asks for
- [ ] No `# Title` line, no section number by hand, no `\tag`
- [ ] Every figure is a file of the user, in `src`, with a caption between its square brackets
- [ ] Every table has a `Table:` line before it
- [ ] No text of the example is left
- [ ] `td.py pdf` says `wrote`, with no error
