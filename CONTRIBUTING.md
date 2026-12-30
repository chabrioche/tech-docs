# Contributing

Thank you for your help! Simple English is fine.

## Principles

- **From Markdown to PDF, and nothing else.**
  The agent writes plain Markdown. The tool makes the PDF. There is no other input and no other output.
- **An example, not an empty page.**
  The skill gives an agent a complete document to adapt. A small model keeps a structure better than it invents one.
- **The layout is in the tool, not in the document.**
  A document has no style, no number written by hand and no HTML. So every document of a template looks the same.
- **Sober.**
  Black, white and gray, with text only on the cover page. A brand adds a logo, one colour, its fonts and its
  legal lines. It never changes the layout.
- **Nothing to install.**
  `scripts/td.py` uses the standard library of Python only, and the browser that the machine already has. It
  reaches no network and writes no file in the skill.
- **Short for small models.**
  `SKILL.md` stays under 170 lines. The details go in the reference of each template.

## Layout

```
skills/tech-docs/              # The skill: this folder alone is enough for an agent
  SKILL.md                     # When to use it, the table of templates, the steps and the rules
  LICENSE.txt                  # MIT license
  references/
    template-<name>.md         # One template: what it is for, its header, its structure, its check list
    markdown.md                # The Markdown that the tool reads
    brand.md                   # The keys of brand.json
    covers.md                  # The four cover pages
  assets/
    templates.json             # The list of templates: type, cover page, what the check asks for
    example-<name>.md          # One complete document for each template, with no figure
    base.css                   # The style that all templates share, and the cover pages
    template-<name>.css        # What one template changes
    brand.example.json         # A brand file to copy
    katex/                     # KaTeX, to draw the equations with no network (MIT license)
  scripts/
    td.py                      # The tool: new, pdf, brand, templates
    tdlib/                     # Its code: the Markdown reader, the checks, the page, the brand, the browser
examples/<template>/           # The PDF of each example at the root, without and with a brand; the rest in src/
examples/tramontane/           # The brand of a fictional company: brand.json, a logo, a font
plugin.json                    # The plugin, in the Agent Plugins format: Codex, Cursor, Copilot, Mistral Vibe
.claude-plugin/                # The plugin and its marketplace for Claude Code
.agents/plugins/               # The marketplace for Codex
gemini-extension.json          # The extension for Gemini CLI
package.json, hooks/           # The plugin for OpenCode, and the hook of Claude Code that gives the rule
DOCS.md                        # The rule that tells an agent when to use the skill, given to each session
docs/install.md                # How to install the skill in each agent
docs/images/                   # The images of the README
tests/test_skill.py            # The checks of the files of the skill
tests/test_tool.py             # The checks of the tool
tests/test_plugin.py           # The checks of the files of the plugin
.github/                       # Tests on GitHub, issue forms and pull request template
```

## Tests

Python 3.11 or later is required. The tests use the standard library only.

```sh
python3 -m unittest discover -s tests -v
```

They check that every template has its example, its style and its reference, that each fault that the tool
knows is found, and that every example makes a page with no fault. With Chrome, Chromium or Edge on the
machine, they also make the PDF of every example.

The tests do not look at the pages. Make the PDF of each example that you changed, look at it, and add an
image of the pages to your pull request:

```sh
python3 skills/tech-docs/scripts/td.py pdf skills/tech-docs/assets/example-note.md -o note.pdf
```

## Rules

- Write everything in English: files, comments, commits and pull requests.
- Change a style in `base.css` when all templates need it, and in `template-<name>.css` otherwise. A style
  loads nothing: no font, no image, no address.
- A colour of the brand is never written in a style. Use the values between braces, such as `{{acc}}`.
- Use only names, values and part numbers that are free to share. The examples are fictional, and they say so.
- Do not add a build step or a dependency to the skill. The tool uses the standard library only and runs on
  Python 3.8.
- A new check in the tool must find no fault in the examples. If it finds one that is real, repair the example.
- A message of the tool says where the fault is and how to repair it, in simple words: a small model reads it.
- The plugin files only point to the skill: they add no tool, no command and no server. When the skill changes,
  raise the version in `plugin.json`, `gemini-extension.json` and `package.json`, with the same value in the three.

## Adding a template

A template is a kind of document: a datasheet, a test report, a user manual.
Open an issue first, with the form "New template", to agree on what it covers. A template comes with five things:

1. One entry in `assets/templates.json`.
2. `assets/template-<name>.css`, with only what differs from `base.css`.
3. One complete and fictional example, `assets/example-<name>.md`, with no figure: the skill holds no drawing.
4. `references/template-<name>.md`, with the same sections as the other templates: best for, header,
   structure, how to write, anti-patterns, check list, example.
5. One row in the table of `SKILL.md`, one cell in the table of templates of the README, and its PDF files in
   `examples/`.

## Proposing a change

`main` is protected: every change goes through a pull request, and the tests must pass.

1. Create a branch from `main`.
2. Keep the change to one topic.
3. Open a pull request that says what changes and why, with an image of each page that changed.

By taking part in this project, you agree to follow its [code of conduct](CODE_OF_CONDUCT.md).
