# Install

The skill is the folder [`skills/tech-docs`](../skills/tech-docs). It follows the
[Agent Skills](https://agentskills.io) format, and the repository is also a plugin for the agents that have plugins.
A plugin adds the skill, and one short rule that tells your agent when to use it. It adds no command, no server and no
hook on your tools.

Choose one way. After the install, start a new session and ask for a technical document as a PDF.

## What it needs

- **Python 3.8 or later.** The tool of the skill uses its standard library only.
- **Chrome, Chromium or Edge.** The tool lets the browser of your machine print the PDF, with no window. It finds
  the browser alone. If yours is in another place, give its path in the variable `TD_BROWSER`.

The skill installs nothing and reaches no network.

## When your agent uses the skill

You do not need to name the skill. Your agent reads its description, and loads it when you ask for a
datasheet, a specification, a note or a report as a PDF.

A small model can forget a skill that you did not ask for. So the plugins for Claude Code, Gemini CLI and OpenCode 1
also give [one short rule](../DOCS.md) to each session. With another agent, copy this rule into the `AGENTS.md`
file of your project, or the file that your agent reads at the start of a session:

```sh
curl -sL https://raw.githubusercontent.com/chabrioche/tech-docs/main/DOCS.md >> AGENTS.md
```

## Any agent

The [skills](https://github.com/vercel-labs/skills) tool copies the skill where your agents read it. It knows more
than 70 agents, and it needs Node.js.

```sh
npx skills add chabrioche/tech-docs        # In this project. It asks which agents you use.
npx skills add chabrioche/tech-docs -g     # For you, in every project.
npx skills add chabrioche/tech-docs -a cursor -a windsurf -y    # For these agents, with no question.
```

- **Update**: `npx skills update tech-docs`
- **Remove**: `npx skills remove tech-docs`

Use this way for Cursor, Windsurf, Cline, Zed, Goose and every agent that is not in the list below.

## Claude Code

In a session:

```text
/plugin install tech-docs --marketplace chabrioche/tech-docs
```

Or from your shell:

```sh
claude plugin install tech-docs --marketplace chabrioche/tech-docs
```

The skill appears as `/tech-docs:tech-docs`, and Claude also uses it alone when you ask for a document as a PDF.

- **Update**: `claude plugin update tech-docs@tech-docs`. To get the updates alone, run `/plugin`, open the
  Marketplaces tab, select `tech-docs` and turn auto-update on.
- **Remove**: `claude plugin uninstall tech-docs@tech-docs`

## Claude on the web, Claude Desktop and Cowork

Open [claude.ai/customize/plugins](https://claude.ai/customize/plugins), add the marketplace
`chabrioche/tech-docs`, then add the plugin. Remove it on the same page.

## Codex

```sh
codex plugin marketplace add chabrioche/tech-docs
codex plugin add tech-docs@tech-docs
```

- **Update**: `codex plugin marketplace upgrade`
- **Remove**: `codex plugin remove tech-docs@tech-docs`

## GitHub Copilot CLI

```sh
copilot plugin marketplace add chabrioche/tech-docs
copilot plugin install tech-docs@tech-docs
```

- **Update**: `copilot plugin update tech-docs`
- **Remove**: `copilot plugin uninstall tech-docs`

## Gemini CLI

```sh
gemini extensions install https://github.com/chabrioche/tech-docs --auto-update
```

- **Update**: `gemini extensions update tech-docs`, when you install without `--auto-update`
- **Remove**: `gemini extensions uninstall tech-docs`

## Mistral Vibe

Vibe loads the plugins of the folder `~/.vibe/plugins`. Use `.vibe/plugins` in a project to install it for this
project only.

```sh
git clone https://github.com/chabrioche/tech-docs ~/.vibe/plugins/tech-docs
```

Run `/plugins` in a session to see it.

- **Update**: `git -C ~/.vibe/plugins/tech-docs pull`, then `/reload-plugins`
- **Remove**: delete the folder

## OpenCode

In the `opencode.json` of your project, with OpenCode 2:

```json
{ "plugins": ["github:chabrioche/tech-docs#main"] }
```

With OpenCode 1:

```json
{ "plugin": ["tech-docs@git+https://github.com/chabrioche/tech-docs.git"] }
```

A copy of the skill in your project wins over the one of the plugin.

- **Update**: with `#main`, OpenCode 2 follows the `main` branch. To choose when it changes, replace `main` with a
  full commit hash. In OpenCode 1, delete its folder in `~/.cache/opencode/packages`, then start again.
- **Remove**: remove the line from `opencode.json`

## By hand

Copy the folder where your agent reads its skills. Most agents read `.agents/skills` in a project.

```sh
git clone https://github.com/chabrioche/tech-docs.git
cp -r tech-docs/skills/tech-docs <your-project>/.agents/skills/     # Most agents
cp -r tech-docs/skills/tech-docs <your-project>/.claude/skills/     # Claude Code
```

## What was tested

| Agent | How it was tested |
| --- | --- |
| OpenCode | The tests call the plugin as OpenCode does. No install with OpenCode itself |
| Claude Code, Codex, Copilot CLI, Gemini CLI, skills | The plugin files are the ones of [tech-schematics](https://github.com/chabrioche/tech-schematics), where a real install was tested. Not tested again here |
| Mistral Vibe, Claude on the web | Written from the documentation. Not tested |

If an install fails, please [open an issue](https://github.com/chabrioche/tech-docs/issues) with the name and
the version of your agent.
