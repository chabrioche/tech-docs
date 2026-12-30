# The cover pages

Every document starts with a cover page: a white page with text only. It shows the type of the document, its
title in large letters, its subtitle, and the fields of the header that exist: `number`, `revision`, `date`,
`status`. With a brand, the logo is at the top and the legal line at the bottom.

Each template has its cover page. Change it with the `cover` key of the header.

| `cover` | What it looks like | Default of |
| --- | --- | --- |
| `band` | A thick rule at the top, a very large title, the fields at the bottom of the page | `datasheet`, `release`, `integration` |
| `classic` | The title on the left at one third of the page, a rule, the fields under it | `spec`, `report`, `interface`, `plan`, `incident` |
| `bottom` | The title at the bottom of the page under a rule, a lot of white above | `note`, `manual`, `design` |
| `centered` | Everything in the middle, with serifs, as on an article or a report | `article` |
| `none` | No cover page | |

## Rules

- A short title reads best: a part number, or less than ten words. Put the rest in `subtitle`.
- A title of more than 14 characters is set in smaller letters, by the tool.
- Do not write the company name in the title. The logo says it.
