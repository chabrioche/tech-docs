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

| Key | What it changes |
| --- | --- |
| `name` | The name in the page headers, and on the cover page when there is no logo |
| `logo` | The logo at the top of the cover page. An SVG, PNG or JPEG file. The path starts at the folder of `brand.json` |
| `color` | One accent colour, as `#rrggbb`: the rules, the bands of the titles, the head of the tables. Without it, they stay black |
| `font_title` | The font of the titles and subtitles, cover page included |
| `font_text` | The font of the text |
| `confidentiality` | A line at the top of the cover page and at the bottom of each page, such as `Internal document` |
| `footer` | The legal line at the bottom of each page |
| `contact` | A site or an address at the bottom of the cover page |
| `paper` | `A4` or `Letter`. The default is `A4` |

## Rules

- **The brand never changes the layout.** It changes the logo, the colour, the fonts and the legal lines. To
  change where things are, choose another template or another cover page.
- **One colour.** The tool chooses black or white for the text on it. A pale colour gives a warning, because a
  rule in a pale colour is hard to see on white.
- **A font is a file or a name.** A file is a `.woff2`, `.woff`, `.ttf` or `.otf` file next to `brand.json`: it
  works on every machine. A name, such as `Inter`, works only where this font is installed. Prefer a file.
- **Only what the user gives.** Do not invent a logo, a colour or a legal line for a real company. Ask for them.

## Commands

```sh
td.py brand --name "Tramontane" --logo logo.svg --color "#fa500f"     # Write brand.json here
td.py brand --font-title SpaceGrotesk.ttf                              # Add or change one key
td.py pdf doc.md --no-brand                                            # One PDF without the brand
td.py pdf doc.md --brand ../other/brand.json                           # One PDF with another brand
```
