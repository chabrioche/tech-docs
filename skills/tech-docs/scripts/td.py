#!/usr/bin/env python3
"""td.py: from a document in Markdown to a PDF. Python 3.8 or later, standard library only.

  td.py new TEMPLATE FILE.md      copy the example of a template
  td.py pdf FILE.md [-o OUT.pdf]  check the document, then write the PDF
  td.py brand [--name ...]        write brand.json, the brand of a company
  td.py templates                 list the templates and the cover pages
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tdlib import brand as br, browser, build, md  # noqa: E402


def cmd_new(a):
    known = build.templates()
    if a.template not in known:
        return fail(f"unknown template `{a.template}`: choose one of " + ", ".join(known))
    out = Path(a.file)
    if out.suffix != ".md":
        return fail("the file must end with .md")
    if out.exists():
        return fail(f"{out} exists already: choose another name")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = (build.ASSETS / f"example-{a.template}.md").read_text(encoding="utf-8")
    out.write_text(text, encoding="utf-8")
    figures = [b[2][1] for b in md.read(text).blocks if b[0] == "fig"]
    for name in figures:
        if not (out.parent / name).exists():
            (out.parent / name).write_bytes((build.ASSETS / name).read_bytes())
    print(f"wrote {out}: the example of a {a.template}, with its {len(figures)} figure(s)")
    print("next: replace its text with yours and keep its structure, then run `td.py pdf` on it")
    return 0


def cmd_pdf(a):
    source = Path(a.file)
    if not source.is_file():
        return fail(f"no file {source}")
    doc = md.read(source.read_text(encoding="utf-8"))
    problems = []
    found = Path(a.brand) if a.brand else br.find(source.resolve().parent)
    if a.brand and not found.is_file():
        return fail(f"no file {found}")
    brand = {} if a.no_brand else br.load(found, problems)
    problems = build.check(doc, source, problems)
    for level, line, text in problems:
        print(f"{level}: " + (f"line {line}: " if line else "") + text)
    errors = sum(1 for p in problems if p[0] == "error")
    if errors:
        print(f"no PDF: correct the {errors} error(s) above, then run the command again")
        return 1
    page = build.page(doc, source, brand)
    out = Path(a.output) if a.output else source.with_suffix(".pdf")
    if a.html:
        Path(a.html).write_text(page, encoding="utf-8")
    exe = browser.find()
    if not exe:
        return fail("no browser found: the PDF needs Chrome, Chromium or Edge on this machine. "
                    "Install one, or give its path in the variable TD_BROWSER")
    with tempfile.TemporaryDirectory() as tmp:
        file = Path(tmp) / "page.html"
        file.write_text(page, encoding="utf-8")
        error = browser.print_pdf(exe, file, out.resolve())
    if error:
        return fail(error)
    used = f", brand of {found}" if brand else ""
    print(f"wrote {out}{used}")
    return 0


def cmd_brand(a):
    out = Path(a.file)
    data = {}
    if out.exists():
        try:
            data = json.loads(out.read_text(encoding="utf-8"))
        except ValueError:
            return fail(f"{out} is not valid JSON: correct it or delete it")
    for key in br.KEYS:
        value = getattr(a, key)
        if value is not None:
            data[key] = value
    if not data:
        return fail("give at least one value, such as --name \"Tramontane\" --logo logo.svg --color \"#fa500f\". "
                    "The keys are: " + ", ".join("--" + k.replace("_", "-") for k in br.KEYS))
    out.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    problems = []
    br.load(out, problems)
    for level, _, text in problems:
        print(f"{level}: {text}")
    print(f"wrote {out}: every document in this folder and under it takes this brand")
    return 1 if any(p[0] == "error" for p in problems) else 0


def cmd_templates(a):
    for name, t in build.templates().items():
        print(f"{name:<10} {t['for']}. Cover: {t['cover']}. Copy: td.py new {name} FILE.md")
    print("covers     " + ", ".join(build.COVERS) + ", none. Choose with the `cover` key of the header")
    return 0


def fail(text):
    print(f"error: {text}")
    return 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="td.py", description="From a document in Markdown to a PDF.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("new", help="copy the example of a template")
    s.add_argument("template")
    s.add_argument("file")
    s.set_defaults(f=cmd_new)
    s = sub.add_parser("pdf", help="check the document, then write the PDF")
    s.add_argument("file")
    s.add_argument("-o", "--output")
    s.add_argument("--brand", help="a brand.json file, in place of the one found near the document")
    s.add_argument("--no-brand", action="store_true", help="ignore brand.json")
    s.add_argument("--html", help=argparse.SUPPRESS)
    s.set_defaults(f=cmd_pdf)
    s = sub.add_parser("brand", help="write brand.json")
    s.add_argument("--file", default="brand.json")
    for key in br.KEYS:
        s.add_argument("--" + key.replace("_", "-"), dest=key)
    s.set_defaults(f=cmd_brand)
    s = sub.add_parser("templates", help="list the templates and the cover pages")
    s.set_defaults(f=cmd_templates)
    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
