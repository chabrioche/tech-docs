<div align="center">

<h1><img alt="Tech Docs" src="docs/images/banner.svg" width="100%"></h1>

**A skill that turns a technical document in Markdown into a clean PDF**

</div>

Ask your agent for a datasheet, a specification, a design document, an interface control document, an integration
manual, a technical note, an article, a user guide, a test plan, a test report, an incident report or a release note.
It writes the document in Markdown, and the skill makes a PDF ready to send or to print: a cover page, a table
of contents, numbered sections, figures, tables and equations, with the brand of your company if you have one.

<p align="center"><img alt="On the left, a Markdown file: what you write. In the middle, your agent with Tech Docs. On the right, the pages of the PDF: a cover page, a table of contents and a page with a table" src="docs/images/how-it-works.svg" width="800"></p>

A Markdown file with what you want to say is all that the document needs. Your agent does the rest with the
skill: it chooses the template, lays out the pages, puts your brand on them and makes the PDF.

Each document comes in its own folder, with the PDF at its root and its sources in `src`:

```text
docs/th12/
  th12.pdf          the PDF, ready to send
  src/
    th12.md         the document, in Markdown
    pinout.svg      its figures
    brand/          a copy of your brand, made by the tool
```

> [!NOTE]
> Feel free to copy the skill and customize all the template for your personal branding.

## What it does

<table>
  <tr>
    <th width="80">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
    <th align="left">You want to</th>
    <th align="left">How it helps</th>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-markdown.svg" width="80"></td>
    <td><b>Write in Markdown</b></td>
    <td>Your agent copies the complete example of a template and replaces its text. Plain Markdown, with a small header for the title, the reference and the revision. No HTML, no LaTeX, no style to write.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-pdf.svg" width="80"></td>
    <td><b>Get a clean PDF</b></td>
    <td>One command checks the document and makes the PDF: a cover page with the name of the document, page headers, and the numbers of the sections, figures, tables and equations. It needs Python and the browser that your machine already has. Nothing to install.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-brand.svg" width="80"></td>
    <td><b>Make it yours</b></td>
    <td>More than twenty settings: the logo, the colour, the fonts, the cover page, the tables, the margins, the top and the bottom of each page, a watermark. Put them in <code>brand.json</code> for every document of a company, or in the header of one document. With no setting, the document is black, white and gray.</td>
  </tr>
</table>

### The templates

Each template has a complete example. Click one to open its PDF.

<table>
  <tr>
    <td align="center" width="33%"><a href="examples/datasheet/datasheet.pdf"><img alt="The first page of the example of a datasheet" src="examples/datasheet/src/preview-page.png" width="100%"></a><br><b>Datasheet</b><br><sub>A part, a module or a product</sub></td>
    <td align="center" width="33%"><a href="examples/spec/spec.pdf"><img alt="The first page of the example of a specification" src="examples/spec/src/preview-page.png" width="100%"></a><br><b>Specification</b><br><sub>A design that a team reviews and keeps</sub></td>
    <td align="center" width="33%"><a href="examples/note/note.pdf"><img alt="The first page of the example of a technical note" src="examples/note/src/preview-page.png" width="100%"></a><br><b>Technical note</b><br><sub>A proposal or a decision to review</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="examples/article/article.pdf"><img alt="The first page of the example of a article" src="examples/article/src/preview-page.png" width="100%"></a><br><b>Article</b><br><sub>A lesson or a scientific report</sub></td>
    <td align="center" width="33%"><a href="examples/manual/manual.pdf"><img alt="The first page of the example of a user guide" src="examples/manual/src/preview-page.png" width="100%"></a><br><b>User guide</b><br><sub>How to install or use a product</sub></td>
    <td align="center" width="33%"><a href="examples/report/report.pdf"><img alt="The first page of the example of a test report" src="examples/report/src/preview-page.png" width="100%"></a><br><b>Test report</b><br><sub>What was measured, and the result</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="examples/release/release.pdf"><img alt="The first page of the example of a release note" src="examples/release/src/preview-page.png" width="100%"></a><br><b>Release note</b><br><sub>What is new, changed and fixed in a version</sub></td>
    <td align="center" width="33%"><a href="examples/integration/integration.pdf"><img alt="The first page of the example of a integration manual" src="examples/integration/src/preview-page.png" width="100%"></a><br><b>Integration manual</b><br><sub>How to put a module in a system</sub></td>
    <td align="center" width="33%"><a href="examples/interface/interface.pdf"><img alt="The first page of the example of a interface control document" src="examples/interface/src/preview-page.png" width="100%"></a><br><b>Interface control document</b><br><sub>The contract between two sides</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="examples/plan/plan.pdf"><img alt="The first page of the example of a test plan" src="examples/plan/src/preview-page.png" width="100%"></a><br><b>Test plan</b><br><sub>Test cases to print and to fill in</sub></td>
    <td align="center" width="33%"><a href="examples/incident/incident.pdf"><img alt="The first page of the example of a incident report" src="examples/incident/src/preview-page.png" width="100%"></a><br><b>Incident report</b><br><sub>What happened, why, and the actions</sub></td>
    <td align="center" width="33%"><a href="examples/design/design.pdf"><img alt="The first page of the example of a design document" src="examples/design/src/preview-page.png" width="100%"></a><br><b>Design document</b><br><sub>The architecture, the options, the reasons</sub></td>
  </tr>
</table>

### The cover pages

Every document starts with a sober cover page. Each template has its own, and one key of the header changes it.

<table>
  <tr>
    <td align="center" width="25%"><a href="examples/datasheet/datasheet-tramontane.pdf"><img alt="The cover page band, with a brand" src="examples/datasheet/src/preview-cover-tramontane.png" width="100%"></a><br><b><code>band</code></b><br><sub>A thick rule and a very large title</sub></td>
    <td align="center" width="25%"><a href="examples/spec/spec-tramontane.pdf"><img alt="The cover page classic, with a brand" src="examples/spec/src/preview-cover-tramontane.png" width="100%"></a><br><b><code>classic</code></b><br><sub>The title, a rule, the fields</sub></td>
    <td align="center" width="25%"><a href="examples/note/note-tramontane.pdf"><img alt="The cover page bottom, with a brand" src="examples/note/src/preview-cover-tramontane.png" width="100%"></a><br><b><code>bottom</code></b><br><sub>The title at the bottom of the page</sub></td>
    <td align="center" width="25%"><a href="examples/article/article-tramontane.pdf"><img alt="The cover page centered, with a brand" src="examples/article/src/preview-cover-tramontane.png" width="100%"></a><br><b><code>centered</code></b><br><sub>In the middle, with serifs</sub></td>
  </tr>
</table>

### The brand

The same datasheet, without a brand and with the brand of a fictional company, Tramontane.

<table>
  <tr>
    <td align="center" width="25%"><a href="examples/datasheet/datasheet.pdf"><img alt="A cover page without a brand" src="examples/datasheet/src/preview-cover.png" width="100%"></a><br><b>No brand</b><br><sub>Black, white and gray</sub></td>
    <td align="center" width="25%"><a href="examples/datasheet/datasheet.pdf"><img alt="A page without a brand" src="examples/datasheet/src/preview-page.png" width="100%"></a><br><b>No brand</b><br><sub>The same text</sub></td>
    <td align="center" width="25%"><a href="examples/datasheet/datasheet-tramontane.pdf"><img alt="A cover page with the brand Tramontane" src="examples/datasheet/src/preview-cover-tramontane.png" width="100%"></a><br><b>With <code>brand.json</code></b><br><sub>The logo and the legal line</sub></td>
    <td align="center" width="25%"><a href="examples/datasheet/datasheet-tramontane.pdf"><img alt="A page with the brand Tramontane" src="examples/datasheet/src/preview-page-tramontane.png" width="100%"></a><br><b>With <code>brand.json</code></b><br><sub>One colour and the font of the titles</sub></td>
  </tr>
</table>

```json
{
  "name": "Tramontane",
  "logo": "logo.svg",
  "color": "#fa500f",
  "font_title": "SpaceGrotesk.ttf",
  "confidentiality": "Internal document",
  "footer": "© 2026 Tramontane, a fictional company"
}
```

### The settings

The same specification as above, with settings in its header only: another type, another cover page, a colour,
a font, light tables, no numbers on the titles, a watermark, and its own page headers and footers.

<table>
  <tr>
    <td align="center" width="33%"><a href="examples/custom/custom.pdf"><img alt="The cover page of the customised document" src="examples/custom/src/preview-cover.png" width="100%"></a><br><b>The cover page</b><br><sub><code>cover</code>, <code>type</code>, <code>color</code>, <code>font_title</code></sub></td>
    <td align="center" width="33%"><a href="examples/custom/custom.pdf"><img alt="The table of contents of the customised document" src="examples/custom/src/preview-contents.png" width="100%"></a><br><b>The contents</b><br><sub><code>contents</code>, <code>watermark</code>, <code>header_left</code>, <code>footer_right</code></sub></td>
    <td align="center" width="33%"><a href="examples/custom/custom.pdf"><img alt="The first page of the customised document" src="examples/custom/src/preview-page.png" width="100%"></a><br><b>The first page</b><br><sub><code>tables</code>, <code>numbering</code>, <code>margin</code>, <code>text_size</code></sub></td>
  </tr>
</table>

```text
---
template: spec
title: A thermostat with hysteresis for a greenhouse roof window
name: Boreal Labs
type: Design file
cover: centered
color: #0f766e
font_title: ../../tramontane/SpaceGrotesk.ttf
text_size: 10.5
margin: 24
justify: no
numbering: no
contents: yes
tables: lines
watermark: Draft
confidentiality: For review
header_left: {name}
header_right: {number} · {status}
footer_left: {title}
footer_right: {page} / {pages}
---
```

Here is what you can change in every template. A setting in `brand.json` works for every document of a folder,
and a setting in the header works for one document.

| You can change | Setting | Values |
| --- | --- | --- |
| The name of the company | `name` | Text |
| The logo and its size | `logo`, `logo_size` | An SVG, PNG or JPEG file, 5 to 30 mm |
| The accent colour | `color` | `#rrggbb`. Black by default |
| The font of the titles and of the text | `font_title`, `font_text` | A font file or the name of a font |
| The size of the text | `text_size` | 8 to 12 points |
| Justified text or not | `justify` | `yes`, `no` |
| The size of the paper | `paper` | `A4`, `Letter` |
| The left and right margins | `margin` | 10 to 30 mm |
| The cover page | `cover` | `band`, `bottom`, `centered`, `classic`, `none` |
| The kind of document that is shown | `type` | Text, such as `Application note` |
| The language of the fixed words | `lang` | `en`, `fr` |
| The numbers of the titles | `numbering` | `yes`, `no` |
| The table of contents and its depth | `contents`, `contents_depth` | `yes`, `short`, `no`, and 1 to 5 levels |
| A new page for each section | `new_page` | `yes`, `no` |
| The look of the tables | `tables` | `grid`, `lines`, `plain` |
| The top of each page | `header_left`, `header_right` | Text, with fields such as `{number}` |
| The bottom of each page | `footer_left`, `footer_right` | Text, with fields such as `{page}` and `{pages}` |
| A confidentiality line | `confidentiality` | Text, such as `Internal document` |
| A legal line and a contact | `footer`, `contact` | Text |
| A watermark across each page | `watermark` | Text, such as `Draft` |

The details of each setting are in [settings.md](skills/tech-docs/references/settings.md).

### The contents and the pages

A long document gets a table of contents on its own page, with the page of each title, and each line is a link.
Each section starts on a new page when the sections are long, so the document has air, and a short document has no page that is almost empty. Two settings, `contents` and `new_page`, turn this
on or off in any template.

<table>
  <tr>
    <td align="center" width="25%"><a href="examples/manual/manual.pdf"><img alt="The cover page of the user guide" src="examples/manual/src/preview-cover.png" width="100%"></a><br><b>The cover page</b></td>
    <td align="center" width="25%"><a href="examples/manual/manual.pdf"><img alt="The table of contents of the user guide" src="examples/manual/src/preview-contents.png" width="100%"></a><br><b>The contents</b></td>
    <td align="center" width="25%"><a href="examples/manual/manual.pdf"><img alt="The first page of the user guide" src="examples/manual/src/preview-page.png" width="100%"></a><br><b>The first page</b></td>
    <td align="center" width="25%"><a href="examples/manual/manual-tramontane.pdf"><img alt="The table of contents of the user guide, with a brand" src="examples/manual/src/preview-contents-tramontane.png" width="100%"></a><br><b>With a brand</b></td>
  </tr>
</table>

### The folder of a document

Each document has its own folder: the PDF at its root, and everything that makes it in `src`. To change a
document later, your agent changes the Markdown file in `src` and makes the PDF again. The tool keeps a copy of
the brand in `src/brand`, so the folder still works when you move it or send it alone.

The PDF carries its own record, with no file to keep next to it. Its properties hold the title, the author,
the reference, the revision, the status, and the version of the tool that made it. One command says if a PDF
is still up to date with its sources:

```text
$ td.py status docs/th12
docs/th12/th12.pdf is older than its sources: the Markdown file, a figure or the brand changed. Run `td.py pdf docs/th12`
```

### The figures

The figures of the examples come from [Tech Schematics](https://github.com/chabrioche/tech-schematics), a skill
that draws technical diagrams as SVG files. Tech Docs does not draw and holds no figure: it puts your figures
in the document, with their numbers and their captions. One skill draws the figure, the other makes the document.

## Install

With any agent, one command copies the skill into your project. It asks which agents you use:

```sh
npx skills add chabrioche/tech-docs
```

Or install it as a plugin of your agent, to get the updates:

| Agent | Install |
| --- | --- |
| Claude Code | `/plugin install tech-docs --marketplace chabrioche/tech-docs` |
| Codex | `codex plugin marketplace add chabrioche/tech-docs`<br>`codex plugin add tech-docs@tech-docs` |
| Copilot CLI | `copilot plugin marketplace add chabrioche/tech-docs`<br>`copilot plugin install tech-docs@tech-docs` |
| Gemini CLI | `gemini extensions install https://github.com/chabrioche/tech-docs --auto-update` |
| Mistral Vibe | `git clone https://github.com/chabrioche/tech-docs ~/.vibe/plugins/tech-docs` |
| OpenCode | `{ "plugins": ["github:chabrioche/tech-docs#main"] }` in `opencode.json` |

Then start a new session and ask for a document as a PDF. See [the install guide](docs/install.md) for Claude on
the web, Cursor and the other agents, for what the skill needs, and for how to update and remove it.

## Learn more

- [The skill](skills/tech-docs/SKILL.md): what your agent reads first
- [Examples](examples/README.md): the PDF of each template, without a brand and with one
- [Install guide](docs/install.md): every agent, and how to update and remove the skill
- [The tool](skills/tech-docs/scripts/td.py): the commands that copy an example, make the PDF and write the brand
- [The Markdown](skills/tech-docs/references/markdown.md): what the tool reads
- [The brand](skills/tech-docs/references/brand.md): the keys of `brand.json`
- [The cover pages](skills/tech-docs/references/covers.md): the four layouts
- [Contributing](CONTRIBUTING.md): the principles, the layout, and how to add a template
- [Code of conduct](CODE_OF_CONDUCT.md)

## License

[MIT](LICENSE). The skill includes [KaTeX](https://katex.org) to draw the equations, under the MIT license. The
font of the fictional brand in `examples/` is [Space Grotesk](https://github.com/floriankarsten/space-grotesk),
under the SIL Open Font License.

<p><img alt="" src="docs/images/footer.svg" width="100%"></p>
