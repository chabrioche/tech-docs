"""From a document in Markdown to one HTML page, ready for the browser to print."""
import html
import json
import re
from pathlib import Path

from . import brand as br
from . import md

SKILL = Path(__file__).resolve().parents[2]
ASSETS = SKILL / "assets"
COVERS = br.COVERS
PAPER = {"a4": ("A4", "210mm", "297mm"), "letter": ("Letter", "215.9mm", "279.4mm")}
WORDS = {
    "en": {"figure": "Figure", "table": "Table", "page": '"Page " counter(page) " of " counter(pages)',
           "contents": "Contents", "pass": ("pass", "passed", "ok"), "fail": ("fail", "failed"),
           "revision": "Revision", "number": "Document", "date": "Date", "status": "Status", "author": "From", "to": "To"},
    "fr": {"figure": "Figure", "table": "Tableau", "page": '"Page " counter(page) " sur " counter(pages)',
           "contents": "Sommaire", "pass": ("conforme", "réussi", "ok", "pass"), "fail": ("non conforme", "échec", "fail"),
           "revision": "Révision", "number": "Référence", "date": "Date", "status": "Statut", "author": "De", "to": "À"},
}
# A short name such as TC-01, REQ-12 or A-03: capital letters, a hyphen, a number.
NAME = re.compile(r"(?<![\w-])[A-Z][A-Z0-9]{0,5}-\d{1,5}(?![\w-])")
# A name that a table keeps on one line: a short name, or a longer reference such as GH-FW-012.
WHOLE = re.compile(r"(?<![\w-])(?=[\w-]{1,16}(?![\w-]))[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-\d+(?![\w-])")
SANS = "Helvetica, Arial, 'Liberation Sans', sans-serif"
SERIF = "'STIX Two Text', 'Times New Roman', Times, 'Liberation Serif', serif"


def whole(text):
    """The HTML of a cell, where the browser cannot cut a name such as TC-01 after its hyphen."""
    parts = re.split(r"(<[^>]*>)", text)
    return "".join(x if x.startswith("<") else WHOLE.sub(r'<span class="name">\g<0></span>', x) for x in parts)


def templates():
    return json.loads((ASSETS / "templates.json").read_text(encoding="utf-8"))


TABLES = {
    "grid": "table { width: 100%; margin: 0; border: 0.75pt solid #111111; } "
            "th { background: {{tint}}; border: 0.5pt solid #111111; } "
            "td { border: 0.5pt solid #9a9a9a; border-left-color: #111111; border-right-color: #111111; } "
            "tbody tr:nth-child(even) td { background: #f6f6f6; }",
    "lines": "table { border: 0; border-top: 1pt solid {{acc}}; border-bottom: 1pt solid {{acc}}; } "
             "th { background: none; border: 0; border-bottom: 0.5pt solid #111111; } "
             "td { border: 0; border-bottom: 0.25pt solid #c8c8c8; } tbody tr:nth-child(even) td { background: none; }",
    "plain": "table { border: 0; } th { background: none; border: 0; border-bottom: 0.5pt solid #111111; } "
             "td { border: 0; } tbody tr:nth-child(even) td { background: none; }",
}
BOXES = {"header_left": "top-left", "header_right": "top-right", "footer_left": "bottom-left", "footer_right": "bottom-right"}


def settings(doc, source, brand, problems=None):
    """The settings of one document: those of brand.json, then those of its header, which win."""
    own = br.settle({k: v for k, v in doc.meta.items() if k in br.KEYS}, Path(source).parent, "the header", 1,
                    [] if problems is None else problems)
    return {**brand, **own}


def content(text, fields):
    """A line of a page header or footer, as a CSS value. {page} and {pages} are counters, the rest is text."""
    if text.strip().lower() == "none":
        return '""'
    text = re.sub(r"\{(\w+)\}", lambda m: m.group(0) if m.group(1) in ("page", "pages") else fields.get(m.group(1), m.group(0)), text)
    parts = [f"counter({x[1:-1]})" if x in ("{page}", "{pages}") else cssq(x) for x in re.split(r"(\{pages?\})", text) if x]
    return " ".join(parts) or '""'


def check(doc, source, brand_problems=(), keep_example=False):
    """All the faults of a document: a list of (level, line, text), errors first by line."""
    problems = list(doc.problems) + list(brand_problems)
    meta, known = doc.meta, templates()

    def add(level, line, text):
        problems.append((level, line, text))

    name = meta.get("template")
    if not name:
        add("error", 1, "the header needs a `template` key: " + ", ".join(known))
    elif name not in known:
        add("error", 1, f"unknown template `{name}`: choose one of " + ", ".join(known))
    if not meta.get("title"):
        add("error", 1, "the header needs a `title` key: it is the name on the cover page")
    settings(doc, source, {}, problems)
    for kind, line, data in doc.blocks:
        if kind == "fig":
            file = (source.parent / data[1])
            if re.match(r"[a-z]+://", data[1]):
                add("error", line, "a figure must be a file next to the document, not a web address")
            elif not file.is_file():
                add("error", line, f"no file {data[1]} for this figure")
            elif file.suffix.lower() not in br.MIME:
                add("error", line, f"a figure must be an SVG, PNG or JPEG file, not {file.suffix}")
            if not data[0]:
                add("warning", line, "this figure has no caption: write it between the square brackets")
    for level, line, text in names(doc):
        add(level, line, text)
    if name in known:
        t = known[name]
        first = next((i for i, b in enumerate(doc.blocks) if b[0] == "h"), len(doc.blocks))
        labels = [b[2] for b in doc.blocks[:first] if b[0] == "label"]
        if len(labels) < len(t["front"]):
            want = " and ".join(f"**{x}**" for x in t["front"])
            add("error", 1, f"a {name} starts with {len(t['front'])} labelled blocks before the first `##` title, such as {want}")
        if sum(1 for b in doc.blocks if b[0] == "h" and b[2][0] == 2) < t["sections"]:
            add("error", 1, f"a {name} needs at least {t['sections']} section with a `##` title")
        example = ASSETS / f"example-{name}.md"
        if example.is_file() and example.resolve() != source.resolve() and not keep_example:
            old = {b[2] for b in md.read(example.read_text(encoding="utf-8")).blocks if b[0] == "p" and len(b[2]) > 60}
            same = [b[1] for b in doc.blocks if b[0] == "p" and b[2] in old]
            for line in same[:3]:
                add("error", line, "this paragraph is still the text of the example: write your own")
            if len(same) > 3:
                add("error", same[3], f"{len(same) - 3} more paragraph(s) are still the text of the example, the next one is here")
    return sorted(problems, key=lambda p: (p[0] != "error", p[1]))


def names(doc):
    """The faults of the short names of a document, such as TC-01: a name is defined when it starts a row of a
    table or a title. A name on two rows, and a name in the text that is not defined, are warnings."""
    found, defined, used = [], set(), []
    clean = lambda cell: cell.strip().strip("`*").strip()  # noqa: E731
    for kind, line, data in doc.blocks:
        if kind == "h":
            m = NAME.match(data[1])
            defined.update([m.group(0)] if m else [])
            used += [(line, x) for x in NAME.findall(data[1])]
        elif kind == "table":
            seen = set()
            for row in data[2]:
                first = clean(row[0])
                if NAME.fullmatch(first):
                    # A table that links names, such as a requirement and its test case, can repeat one.
                    if first in seen and not any(NAME.fullmatch(clean(c)) for c in row[1:]):
                        found.append(("warning", line, f"`{first}` is on two rows of this table: give each row its own name"))
                    seen.add(first)
                used += [(line, x) for cell in row[1:] for x in NAME.findall(cell)]
            defined |= seen
            used += [(line, x) for x in NAME.findall(data[0] or "")]
        elif kind in ("p", "note"):
            used += [(line, x) for x in NAME.findall(data)]
        elif kind == "list":
            used += [(line, x) for item in data for x in NAME.findall(item[2])]
    prefix = lambda x: x.rsplit("-", 1)[0]  # noqa: E731
    families = [prefix(x) for x in defined]
    told = set()
    for line, x in used:
        # Only for a family of names of this document: RS-485 or a reference of another document is not one.
        if x not in defined and x not in told and families.count(prefix(x)) >= 2:
            told.add(x)
            near = ", ".join(sorted(d for d in defined if prefix(d) == prefix(x))[:4])
            found.append(("warning", line, f"`{x}` is in the text, but no row of a table and no title starts with it. "
                                           f"This document has {near}: correct the name, or add its row"))
    return found


def long_sections(doc):
    """True when the sections are long enough to start each one on a new page: a third of a page on average."""
    sizes = []
    for block in doc.blocks:
        if block[0] == "h" and block[2][0] == 2:
            sizes.append(0)
        elif sizes:
            sizes[-1] += 14 if block[0] == "fig" else 2 + len(str(block[2])) // 90
    return bool(sizes) and sum(sizes) / len(sizes) >= 12


def cssq(text):
    return '"' + str(text).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ") + '"'


def page(doc, source, brand, pages=None):
    """The whole HTML page of a checked document."""
    meta = doc.meta
    brand = settings(doc, source, brand)
    t = dict(templates()[meta["template"]])
    if "numbering" in brand:
        t["numbered"] = brand["numbering"] == "yes"
    contents = brand.get("contents") or ("yes" if t.get("toc") else "no")
    lang = brand.get("lang", "en")
    w = {**WORDS[lang], **{k: v.get(lang, v["en"]) for k, v in t.get("words", {}).items()}}
    maths = []
    e = html.escape

    def il(text):
        return md.inline(text, maths)

    kind = brand.get("type") or t["type"].get(lang, t["type"]["en"])
    title, sub, number = meta["title"], meta.get("subtitle", ""), meta.get("number", "")
    rev = f"{w['revision']} {meta['revision']}" if meta.get("revision") else ""
    # The blocks.
    count = {"h2": 0, "h3": 0, "fig": 0, "tab": 0, "eq": 0}
    first = next((i for i, b in enumerate(doc.blocks) if b[0] == "h"), len(doc.blocks))

    def verdict(cell):
        """A cell that says only Pass or Fail gets its class, so that the result stands out."""
        word = cell.strip().lower()
        return ' class="pass"' if word in w["pass"] else ' class="fail"' if word in w["fail"] else ""

    toc = []
    titles = [0, 0, 0, 0, 0]
    depth = int(brand.get("contents_depth", 2))

    def render(blocks, front=False):
        out = []
        open_blk = False
        for kind_, _, data in blocks:
            if kind_ == "label":
                if front:
                    out.append(("</div>" if open_blk else "") + f'<div class="blk"><p class="lab">{il(data)}</p>')
                    open_blk = True
                else:
                    out.append(f"<p><strong>{il(data)}</strong></p>")
            elif kind_ == "p":
                out.append(f"<p>{il(data)}</p>")
            elif kind_ == "h":
                level, text = data
                # Five levels of titles, from `##` to `######`, numbered 1, 1.1, down to 1.1.1.1.1.
                titles[level - 2] += 1
                titles[level - 1:] = [0] * (6 - level)
                count["h2"] = titles[0]
                here = [str(n) for n in titles[:level - 1]]
                num = ".".join(here) + (". " if level == 2 else " ")
                if not t["numbered"] or re.match(r"\d", text):
                    num = ""
                anchor = "s" + "_".join(here)
                toc.append((level, anchor, f"{num}{il(text)}"))
                out.append(f'<h{level} id="{anchor}">{num}{il(text)}</h{level}>')
            elif kind_ == "list":
                out.append(_list(data, il))
            elif kind_ == "code":
                out.append(f"<pre><code>{e(data[1])}</code></pre>")
            elif kind_ == "eq":
                maths.append(data)
                n = ""
                if "\\tag" not in data:
                    count["eq"] += 1
                    n = f'<span class="eqn">({count["eq"]})</span>'
                out.append(f'<div class="eq"><span class="tex" data-d="1" data-n="{len(maths) - 1}"></span>{n}</div>')
            elif kind_ == "fig":
                count["fig"] += 1
                file = source.parent / data[1]
                style = ""
                if file.suffix.lower() == ".svg":
                    m = re.search(r'<svg[^>]*?\swidth="(\d+(?:\.\d+)?)(?:px)?"', file.read_text(encoding="utf-8", errors="replace"))
                    if m:
                        style = f' style="width: {float(m.group(1)) * 0.63:.0f}px"'
                cap = f"<figcaption><strong>{w['figure']} {count['fig']}.</strong> {il(data[0])}</figcaption>" if data[0] else ""
                out.append(f'<figure><img alt="" src="{br.data_uri(file)}"{style}>{cap}</figure>')
            elif kind_ == "table":
                cap, head, body = data
                count["tab"] += 1 if cap else 0  # a table with no caption has no number
                c = f"<p><strong>{w['table']} {count['tab']}.</strong> {il(cap)}</p>" if cap else ""
                rows = "".join("<tr>" + "".join(f"<td{verdict(x)}>{whole(il(x))}</td>" for x in r) + "</tr>" for r in body)
                out.append(f'<div class="tab">{c}<table><thead><tr>' + "".join(f"<th>{whole(il(x))}</th>" for x in head)
                           + f"</tr></thead><tbody>{rows}</tbody></table></div>")
            elif kind_ == "note":
                out.append(f'<div class="note"><p>{il(data)}</p></div>')
            elif kind_ == "break":
                out.append('<div class="break"></div>')
        if open_blk:
            out.append("</div>")
        return "\n".join(out)

    front = render(doc.blocks[:first], front=True)
    body = render(doc.blocks[first:])
    # The first page of the text.
    short = e(number or title)
    mast = f'<div class="mast"><div class="short">{short}</div><div class="doc"><b>{e(kind)}</b>{e(rev)}</div></div>'
    if sub and number == title:
        head = f"<h1>{il(sub)}</h1>"
    else:
        head = f"<h1>{il(title)}</h1>" + (f'<p class="sub">{il(sub)}</p>' if sub else "")
    rows = "".join(f"<div><span>{e(w[k])}</span><b>{il(meta[k])}</b></div>" for k in t["meta"] if meta.get(k))
    ctl = f'<div class="ctl">{rows}</div>' if rows else ""
    front = f'<div class="front">{front}</div>' if front else ""
    toc_page = ""
    if contents == "short" and toc:
        front += (f'<div class="toc"><p class="lab">{e(w["contents"])}</p><ul>'
                  + "".join(f'<li><a href="#{m}">{x}</a></li>' for level, m, x in toc if level == 2) + "</ul></div>")
    elif contents == "yes" and toc:
        rows = "".join(f'<li class="l{level}"><a href="#{m}"><span>{x}</span><i></i><b>{(pages or {}).get(m, "")}</b></a></li>'
                       for level, m, x in toc if level - 1 <= depth)
        toc_page = f'<section class="contents"><p class="ct">{e(w["contents"])}</p><ul>{rows}</ul></section>'
    # The cover page.
    cover = brand.get("cover") or t["cover"]
    name = brand.get("name", "")
    foot = " · ".join(x for x in (brand.get("footer"), brand.get("contact")) if x)
    conf = brand.get("confidentiality", "")
    cov = ""
    if cover != "none":
        logo = f'<img class="logo" alt="{e(name)}" src="{br.data_uri(brand["logo"])}">' if brand.get("logo") else f"<b>{e(name)}</b>"
        fields = [(w[k], meta[k]) for k in ("number", "revision", "date", "status") if meta.get(k)]
        grid = "".join(f"<div><span>{e(k)}</span><b>{e(v)}</b></div>" for k, v in fields)
        line = " · ".join(x for x in (meta.get("author"), rev, meta.get("date"), meta.get("status")) if x)
        size = " c-long" if len(title) > 14 else ""
        cov = (f'<section class="cover cv-{cover}{size}"><div class="c-bar"></div>'
               f'<div class="c-top">{logo}<span>{e(conf)}</span></div>'
               f'<div class="c-mid"><p class="c-k">{e(kind)}</p><div class="c-r"></div><p class="c-t">{il(title)}</p>'
               f'<p class="c-s">{il(sub)}</p><div class="c-r"></div><p class="c-m">{e(line)}</p>'
               f'<div class="c-g">{grid}</div></div><div class="c-foot">{e(foot)}</div></section>')
    # The style.
    color = brand.get("color", "#111111")
    paper = PAPER[brand.get("paper", "A4").lower()]
    fields = {k: meta.get(k, "") for k in ("title", "subtitle", "number", "revision", "date", "status", "author")}
    fields.update(name=name, type=kind)
    extra = ""
    for key, box in BOXES.items():
        if key in brand:
            extra += f"@page {{ @{box} {{ content: {content(brand[key], fields)}; }} }}\n"
    if "text_size" in brand:
        extra += f"html {{ font-size: {brand['text_size']:g}pt; }}\n"
    if "margin" in brand:
        extra += f"@page {{ margin-left: {brand['margin']:g}mm; margin-right: {brand['margin']:g}mm; }}\n"
    if "logo_size" in brand:
        extra += f".c-top .logo {{ max-height: {brand['logo_size']:g}mm; max-width: 100mm; }}\n"
    if "justify" in brand:
        how = "justify; hyphens: auto" if brand["justify"] == "yes" else "left; hyphens: manual"
        extra += f"body p, body li {{ text-align: {how}; }}\n"
    if (brand.get("new_page") or ("yes" if t.get("new_page") and long_sections(doc) else "no")) == "yes":
        extra += "h2 { break-before: page; margin-top: 0; }\n"
    if "tables" in brand:
        extra += TABLES[brand["tables"]] + "\n"
    mark = f'<div class="wm"><span>{e(brand["watermark"])}</span></div>' if brand.get("watermark") else ""
    faces, fonts = "", {}
    for key, default in (("font_title", None), ("font_text", None)):
        value = brand.get(key)
        if isinstance(value, Path):
            faces += (f"@font-face {{ font-family: 'td-{key}'; src: url('{value.as_uri()}') "
                      f"format('{br.FONT[value.suffix.lower()]}'); font-weight: 100 900; }}\n")
            fonts[key] = f"'td-{key}'"
        elif value:
            fonts[key] = "'" + value.replace("'", "") + "'"
    tokens = {
        "acc": color, "on_acc": br.on(color), "tint": br.tint(color) if "color" in brand else "#d6d6d6",
        "paper": paper[0], "page_w": paper[1], "page_h": paper[2],
        "head_left": cssq(" · ".join(x for x in (name, number or title) if x)),
        "head_right": cssq(" · ".join(x for x in (kind, rev) if x)),
        "foot_left": cssq(" · ".join(x for x in (conf, brand.get("footer")) if x)),
        "page_label": w["page"], "sans": SANS, "serif": SERIF,
    }
    css = faces
    for file in ("base.css", f"template-{meta['template']}.css"):
        css += (ASSETS / file).read_text(encoding="utf-8")
    if "font_text" in fonts:
        css += f"\nhtml, .cover {{ font-family: {fonts['font_text']}, {SANS}; }}\n"
    if "font_title" in fonts:
        css += (f"\nh1, h2, h3, h4, h5, h6, .contents .ct, .mast .short, .mast .doc b, .front p.lab, .c-t, .c-k "
                f"{{ font-family: {fonts['font_title']}, {SANS}; }}\n")
    css += extra
    css = re.sub(r"\{\{(\w+)\}\}", lambda m: tokens[m.group(1)], css)
    tex = ""
    if maths:
        k = (ASSETS / "katex").as_uri()
        tex = (f'<link rel="stylesheet" href="{k}/katex.min.css"><script src="{k}/katex.min.js"></script>'
               "<script>var M=" + json.dumps(maths).replace("</", "<\\/") + ";"
               "window.addEventListener('DOMContentLoaded',function(){document.querySelectorAll('.tex').forEach(function(e){"
               "var s=M[+e.getAttribute('data-n')];try{katex.render(s,e,{displayMode:e.hasAttribute('data-d'),"
               "throwOnError:false})}catch(x){e.textContent=s}})});</script>")
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{e(title)}</title>'
            f"<style>{css}</style>{tex}</head><body>{mark}{cov}{toc_page}{mast}{head}{ctl}{front}\n{body}</body></html>")


def _list(items, il):
    out, tag_top = [], "ol" if items and items[0][1] else "ul"
    out.append(f"<{tag_top}>")
    sub = None
    for i, (nested, ordered, text) in enumerate(items):
        if nested and i:
            if sub is None:
                sub = "ol" if ordered else "ul"
                out[-1] = out[-1][:-5] + f"<{sub}>"
            out.append(f"<li>{il(text)}</li>")
        else:
            if sub:
                out.append(f"</{sub}></li>")
                sub = None
            out.append(f"<li>{il(text)}</li>")
    if sub:
        out.append(f"</{sub}></li>")
    out.append(f"</{tag_top}>")
    return "".join(out)
