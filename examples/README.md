<div align="center">

<h1><img alt="Example Documents" src="../docs/images/banner-examples.svg" width="100%"></h1>

**The PDF of each template, without a brand and with the brand of a fictional company**

</div>

## What is here

<table>
  <tr>
    <th width="80">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
    <th align="left">You want to</th>
    <th align="left">How it helps</th>
  </tr>
  <tr>
    <td width="80"><img alt="" src="../docs/images/feature-markdown.svg" width="80"></td>
    <td><b>See a source</b></td>
    <td>Each PDF comes from one Markdown file of the skill, the example of its template. Open it to see what an agent writes: a small header, then plain text.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="../docs/images/feature-pdf.svg" width="80"></td>
    <td><b>See a PDF</b></td>
    <td>Each example is made with one command, <code>td.py pdf</code>, with nothing else. What you see is what your agent gets.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="../docs/images/feature-brand.svg" width="80"></td>
    <td><b>See a brand</b></td>
    <td>Tramontane is a fictional company. Its folder has the four files of a brand: <code>brand.json</code>, a logo, a font and the license of the font.</td>
  </tr>
</table>

### Without a brand

Black, white and gray. Click a page to open its PDF.

<table>
  <tr>
    <td align="center" width="25%"><a href="no-brand/datasheet.pdf"><img alt="The first page of the datasheet, without a brand" src="previews/no-brand-datasheet-page.png" width="100%"></a><br><b>Datasheet</b><br><sub>A part, a module or a product</sub></td>
    <td align="center" width="25%"><a href="no-brand/spec.pdf"><img alt="The first page of the spec, without a brand" src="previews/no-brand-spec-page.png" width="100%"></a><br><b>Specification</b><br><sub>A design that a team reviews and keeps</sub></td>
    <td align="center" width="25%"><a href="no-brand/note.pdf"><img alt="The first page of the note, without a brand" src="previews/no-brand-note-page.png" width="100%"></a><br><b>Technical note</b><br><sub>A proposal or a decision to review</sub></td>
    <td align="center" width="25%"><a href="no-brand/article.pdf"><img alt="The first page of the article, without a brand" src="previews/no-brand-article-page.png" width="100%"></a><br><b>Article</b><br><sub>A lesson or a scientific report</sub></td>
  </tr>
</table>

### With a brand

The same documents with the [brand file](tramontane/brand.json) of Tramontane: a logo, one colour, a font for the
titles and two legal lines.

<table>
  <tr>
    <td align="center" width="25%"><a href="tramontane/datasheet.pdf"><img alt="The first page of the datasheet, with the brand Tramontane" src="previews/tramontane-datasheet-page.png" width="100%"></a><br><b>Datasheet</b><br><sub>A part, a module or a product</sub></td>
    <td align="center" width="25%"><a href="tramontane/spec.pdf"><img alt="The first page of the spec, with the brand Tramontane" src="previews/tramontane-spec-page.png" width="100%"></a><br><b>Specification</b><br><sub>A design that a team reviews and keeps</sub></td>
    <td align="center" width="25%"><a href="tramontane/note.pdf"><img alt="The first page of the note, with the brand Tramontane" src="previews/tramontane-note-page.png" width="100%"></a><br><b>Technical note</b><br><sub>A proposal or a decision to review</sub></td>
    <td align="center" width="25%"><a href="tramontane/article.pdf"><img alt="The first page of the article, with the brand Tramontane" src="previews/tramontane-article-page.png" width="100%"></a><br><b>Article</b><br><sub>A lesson or a scientific report</sub></td>
  </tr>
</table>

### The files

| Template | Source | Without a brand | With a brand |
| --- | --- | --- | --- |
| Datasheet | [example-datasheet.md](../skills/tech-docs/assets/example-datasheet.md) | [no-brand/datasheet.pdf](no-brand/datasheet.pdf) | [tramontane/datasheet.pdf](tramontane/datasheet.pdf) |
| Specification | [example-spec.md](../skills/tech-docs/assets/example-spec.md) | [no-brand/spec.pdf](no-brand/spec.pdf) | [tramontane/spec.pdf](tramontane/spec.pdf) |
| Technical note | [example-note.md](../skills/tech-docs/assets/example-note.md) | [no-brand/note.pdf](no-brand/note.pdf) | [tramontane/note.pdf](tramontane/note.pdf) |
| Article | [example-article.md](../skills/tech-docs/assets/example-article.md) | [no-brand/article.pdf](no-brand/article.pdf) | [tramontane/article.pdf](tramontane/article.pdf) |

Everything in these documents is fictional: the parts, the projects, the course and the company.

## Make them again

```sh
python3 skills/tech-docs/scripts/td.py pdf skills/tech-docs/assets/example-note.md --no-brand -o examples/no-brand/note.pdf
python3 skills/tech-docs/scripts/td.py pdf skills/tech-docs/assets/example-note.md --brand examples/tramontane/brand.json -o examples/tramontane/note.pdf
```

## Learn more

- [The skill](../skills/tech-docs/SKILL.md): what your agent reads first
- [The brand](../skills/tech-docs/references/brand.md): the keys of `brand.json`
- [The cover pages](../skills/tech-docs/references/covers.md): the four layouts
- [Tech Schematics](https://github.com/chabrioche/tech-schematics): the skill that drew the figures

## License

[MIT](../LICENSE). The font of the brand is Space Grotesk, under the
[SIL Open Font License](tramontane/SpaceGrotesk-OFL.txt).

<p><img alt="" src="../docs/images/footer.svg" width="100%"></p>
