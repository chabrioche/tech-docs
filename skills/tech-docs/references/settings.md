# The settings

A setting changes how the document looks. Every setting is optional, and every setting works in two places:

- In `brand.json`, for every document of the folder. See [brand.md](brand.md).
- In the header of one document, for this document only. The header wins.

```text
---
template: report
title: Output voltage of the SB-4 board
cover: band
color: #0b5fff
tables: lines
watermark: Draft
footer_right: {page} / {pages}
---
```

## The list

| Setting | Value | What it changes |
| --- | --- | --- |
| `name` | Text | The name of the company in the page headers, and on the cover page when there is no logo |
| `logo` | A file | The logo at the top of the cover page. An SVG, PNG or JPEG file |
| `logo_size` | 5 to 30 | The height of the logo, in mm. The default is 11 |
| `color` | `#rrggbb` | The accent colour: the rules, the bands of the titles, the head of the tables. The default is black |
| `font_title` | A file or a name | The font of the titles and subtitles, cover page included |
| `font_text` | A file or a name | The font of the text |
| `text_size` | 8 to 12 | The size of the text, in points. The default is 9.5 to 10.5, by the template: `11` is a bit larger, `9` a bit smaller |
| `justify` | `yes` or `no` | Lines of the same width, or lines that end where the words end |
| `paper` | `A4` or `Letter` | The size of the page. The default is `A4` |
| `margin` | 10 to 30 | The left and right margins of the page, in mm. The default is 18 |
| `cover` | `band`, `bottom`, `centered`, `classic`, `none` | The cover page. See [covers.md](covers.md) |
| `type` | Text | The kind of document on the cover page and in the headers, such as `Application note` |
| `lang` | `en` or `fr` | The fixed words, such as "Page 2 of 6". The default is `en` |
| `numbering` | `yes` or `no` | The numbers in front of the section titles |
| `contents` | `yes`, `short` or `no` | `yes`: a table of contents on its own page, after the cover page, with the page of each title. Each line is a link. `short`: a small list on the first page. `yes` by default in `spec`, `manual` and `report` |
| `contents_depth` | 1 to 5 | How many levels of titles the table of contents shows. The default is 2: sections and subsections |
| `new_page` | `yes` or `no` | Each section with a `##` title starts on a new page, to give the document air. With no value, the tool chooses: a new page in `datasheet`, `spec`, `manual` and `report` when the sections are long, and no new page when they are short, so that a short document has no page that is almost empty |
| `tables` | `grid`, `lines`, `plain` | All the lines of the table, only the horizontal lines, or only a line under the head |
| `header_left`, `header_right` | Text | The top of each page |
| `footer_left`, `footer_right` | Text | The bottom of each page |
| `confidentiality` | Text | A line at the top of the cover page and at the bottom of each page, such as `Internal document` |
| `footer` | Text | The legal line at the bottom of each page |
| `contact` | Text | A site or an address at the bottom of the cover page |
| `watermark` | Text | A large gray word across each page, such as `Draft` |

## The top and the bottom of each page

In `header_left`, `header_right`, `footer_left` and `footer_right`, a word between braces is replaced:
`{title}`, `{subtitle}`, `{number}`, `{revision}`, `{date}`, `{status}`, `{author}`, `{name}`, `{type}`,
`{page}` and `{pages}`. Write `none` to leave a place empty.

```text
header_left: {name}
header_right: {number} · Revision {revision}
footer_left: none
footer_right: {page} / {pages}
```

## Rules

- **Change only what the user asks for.** With no setting, a template is complete and sober. Do not add a
  colour, a watermark or a font that nobody asked for.
- **A file path starts at the folder of the file that names it**: the folder of `brand.json`, or the folder of
  the document.
- **A wrong value is an error.** `td.py pdf` says which setting, and what its value must be.
- **What a setting cannot change**: where the blocks of a template are. For this, choose another template.
