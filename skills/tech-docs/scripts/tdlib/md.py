"""A small Markdown reader. It reads the subset that references/markdown.md describes, and nothing else."""
import html
import re

from .brand import KEYS as SETTINGS

KEYS = ("template", "title", "subtitle", "number", "revision", "date", "status", "author", "to") + tuple(SETTINGS)


class Doc:
    def __init__(self):
        self.meta = {}
        self.blocks = []      # (kind, line, data)
        self.problems = []    # (level, line, text)

    def problem(self, level, line, text):
        self.problems.append((level, line, text))


def read(text):
    """Text of a document -> Doc, with its header and its blocks."""
    doc = Doc()
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0
    if lines and lines[0].strip() == "---":
        i = 1
        while i < len(lines) and lines[i].strip() != "---":
            line = lines[i]
            if line.strip():
                m = re.match(r"([A-Za-z_]+)\s*:\s*(.*)$", line)
                if not m:
                    doc.problem("error", i + 1, "this line of the header is not `key: value`")
                else:
                    key, value = m.group(1).lower(), m.group(2).strip()
                    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
                        value = value[1:-1]
                    if key not in KEYS:
                        doc.problem("warning", i + 1, f"unknown key `{key}` in the header, it is not used")
                    doc.meta[key] = value
            i += 1
        if i == len(lines):
            doc.problem("error", 1, "the header has no closing `---` line")
        i += 1
    else:
        doc.problem("error", 1, "the document must start with a header between two `---` lines")
    _blocks(doc, lines, i)
    return doc


def _blocks(doc, lines, i):
    n = len(lines)
    caption = None
    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        start = i + 1
        if s.startswith("```"):
            lang = s[3:].strip()
            j = i + 1
            while j < n and not lines[j].strip().startswith("```"):
                j += 1
            if j == n:
                doc.problem("error", start, "this code block has no closing ``` line")
            doc.blocks.append(("code", start, (lang, "\n".join(lines[i + 1:j]))))
            i = j + 1
        elif s.startswith("$$"):
            j = i
            body = s[2:]
            while "$$" not in body and j + 1 < n:
                j += 1
                body += "\n" + lines[j]
            if "$$" not in body:
                doc.problem("error", start, "this equation has no closing `$$`")
            doc.blocks.append(("eq", start, body.split("$$")[0].strip()))
            i = j + 1
        elif re.match(r"#{1,6} ", s):
            level = len(s) - len(s.lstrip("#"))
            if level == 1:
                doc.problem("error", start, "no `# Title` line: the title is the `title` key of the header")
            if level > 3:
                doc.problem("warning", start, "a title of level 4 or more is shown as level 3")
            doc.blocks.append(("h", start, (min(max(level, 2), 3), s[level:].strip())))
            i += 1
        elif s.startswith("|") and i + 1 < n and re.match(r"\|?\s*:?-{2,}", lines[i + 1].strip()):
            rows = []
            j = i
            while j < n and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1
            head, body = rows[0], rows[2:]
            for r in body:
                if len(r) != len(head):
                    doc.problem("warning", start, f"a row of this table has {len(r)} cells, the header has {len(head)}")
            doc.blocks.append(("table", start, (caption, head, body)))
            caption = None
            i = j
        elif re.match(r"Table\s*:", s):
            caption = s.split(":", 1)[1].strip()
            i += 1
        elif re.match(r"!\[.*\]\(.*\)$", s):
            m = re.match(r"!\[(.*)\]\((.*?)\)$", s)
            doc.blocks.append(("fig", start, (m.group(1).strip(), m.group(2).strip())))
            i += 1
        elif s.startswith(">"):
            j = i
            body = []
            while j < n and lines[j].strip().startswith(">"):
                body.append(lines[j].strip()[1:].strip())
                j += 1
            doc.blocks.append(("note", start, " ".join(body)))
            i = j
        elif re.match(r"([-*]|\d+\.) ", s):
            items = []
            j = i
            while j < n and lines[j].strip():
                raw = lines[j]
                m = re.match(r"(\s*)([-*]|\d+\.) (.*)$", raw)
                if m:
                    items.append([len(m.group(1)) >= 2, m.group(2)[0].isdigit(), m.group(3).strip()])
                elif items:
                    items[-1][2] += " " + raw.strip()
                j += 1
            doc.blocks.append(("list", start, items))
            i = j
        elif re.match(r"(-{3,}|\*{3,})$", s):
            doc.blocks.append(("break", start, None))
            i += 1
        else:
            if s.startswith("<") and re.match(r"</?[a-zA-Z]", s):
                doc.problem("error", start, "HTML is not read: write this in Markdown")
            j = i
            body = []
            while j < n and lines[j].strip() and not re.match(r"(#{1,6} |```|\$\$|\||>|!\[|([-*]|\d+\.) )", lines[j].strip()):
                body.append(lines[j].strip())
                j += 1
            if not body:
                body, j = [s], i + 1
            text = " ".join(body)
            m = re.match(r"\*\*([^*]+)\*\*$", text)
            doc.blocks.append(("label", start, m.group(1).strip()) if m else ("p", start, text))
            i = j
    if caption:
        doc.problem("warning", n, "a `Table:` line has no table after it")


def inline(text, maths):
    """One line of Markdown -> HTML. The mathematics goes to the list `maths`."""
    keep = []

    def hold(value):
        keep.append(value)
        return f"\x00{len(keep) - 1}\x00"

    text = re.sub(r"`([^`]+)`", lambda m: hold(f"<code>{html.escape(m.group(1))}</code>"), text)

    def tex(m):
        maths.append(m.group(1))
        return hold(f'<span class="tex" data-n="{len(maths) - 1}"></span>')

    text = re.sub(r"\$(\S(?:[^$\n]*?\S)?)\$", tex, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: hold(f'<a href="{html.escape(m.group(2))}">') + m.group(1) + "</a>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub("\x00(\\d+)\x00", lambda m: keep[int(m.group(1))], text)
