# The brand of a company

The brand is one JSON file, `brand.json`. Put it in the folder of the documents, or in a folder above it: every
document under it takes the brand. Every key is optional.

```json
{
  "name": "Tramontane",
  "logo": "logo.svg",
  "color": "#fa500f",
  "font_title": "SpaceGrotesk.ttf",
  "font_text": "Inter",
  "confidentiality": "Internal document",
  "footer": "© 2026 Tramontane",
  "contact": "tramontane.example",
  "paper": "A4"
}
```

`brand.json` takes every setting of [settings.md](settings.md): the name, the logo, the colour and the fonts,
and also the cover page, the tables, the margins, the top and the bottom of each page. A setting in the header
of a document wins over the same setting in `brand.json`.

## Rules

- **The brand never moves the blocks of a template.** It changes the logo, the colour, the fonts, the lines
  and the other settings. To change where things are, choose another template or another cover page.
- **One colour.** The tool chooses black or white for the text on it. A pale colour gives a warning, because a
  rule in a pale colour is hard to see on white.
- **A font is a file or a name.** A file is a `.woff2`, `.woff`, `.ttf` or `.otf` file next to `brand.json`: it
  works on every machine. A name, such as `Inter`, works only where this font is installed. Prefer a file.
- **Only what the user gives.** Do not invent a logo, a colour or a legal line for a real company. Ask for them.

## The copy of the brand

When `td.py pdf` makes a document with a brand, it copies `brand.json`, the logo and the font files into
`src/brand`, in the folder of the document. A `brand.json` in a folder above always wins. The copy is used only
when there is none, for example after the folder was moved or sent alone. Do not change the copy by hand.

## Commands

```sh
td.py brand --name "Tramontane" --logo logo.svg --color "#fa500f"     # Write brand.json here
td.py brand --font-title SpaceGrotesk.ttf                              # Add or change one key
td.py pdf docs/th12 --no-brand                                         # One PDF without the brand
td.py pdf docs/th12 --brand other/brand.json                           # One PDF with another brand
```
