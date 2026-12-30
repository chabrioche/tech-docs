#!/usr/bin/env python3
"""td.py: from a document in Markdown to a PDF. Python 3.8 or later, standard library only.

  td.py new TEMPLATE FOLDER       make the folder of a document, with the example of a template in FOLDER/src
  td.py pdf FOLDER [-o OUT.pdf]   check the document, then write the PDF at the root of its folder
  td.py status FOLDER             say if the PDF is up to date with its sources
  td.py brand [--name ...]        write brand.json, the brand of a company
  td.py templates                 list the templates and the cover pages
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # the tool writes nothing in the folder of the skill
sys.path.insert(0, str(Path(__file__).resolve().parent))
from tdlib import brand as br, browser, build, md, meta  # noqa: E402


def cmd_new(a):
    known = build.templates()
    if a.template not in known:
        return fail(f"unknown template `{a.template}`: choose one of " + ", ".join(known))
    folder = Path(a.folder)
    if folder.suffix == ".md":
        folder = folder.with_suffix("")
    if folder.exists():
        return fail(f"{folder} exists already: choose another name, or change the document that is in it")
    out = folder / "src" / (folder.name + ".md")
    out.parent.mkdir(parents=True)
    out.write_text((build.ASSETS / f"example-{a.template}.md").read_text(encoding="utf-8"), encoding="utf-8")
    print(f"wrote {out}: the example of the template `{a.template}`")
    print(f"next: replace its text with yours and keep its structure, then run `td.py pdf {folder}`")
    print(f"the PDF will be {folder / (folder.name + '.pdf')}. Figures go in {out.parent}, next to the Markdown file")
    return 0


def source_of(target):
    """The Markdown file of a document, from its folder or from the file itself. -> (file, error)"""
    target = Path(target)
    if target.is_file():
        return target, None
    if not target.is_dir():
        return None, f"no file or folder {target}"
    for folder in (target / "src", target):
        found = sorted(folder.glob("*.md")) if folder.is_dir() else []
        named = [f for f in found if f.stem == target.resolve().name]
        if named or len(found) == 1:
            return (named or found)[0], None
        if found:
            return None, f"{folder} has {len(found)} Markdown files: give the file, such as {found[0]}"
    return None, f"no Markdown file in {target / 'src'}"


def cmd_pdf(a):
    source, error = source_of(a.file)
    if error:
        return fail(error)
    doc = md.read(source.read_text(encoding="utf-8"))
    problems = []
    in_src = source.resolve().parent.name == "src"
    kept = source.resolve().parent / "brand" / "brand.json"
    found = Path(a.brand) if a.brand else br.find(source.resolve().parent)
    if a.brand and not found.is_file():
        return fail(f"no file {found}")
    if found is None and in_src and kept.is_file():
        found = kept
    brand = {} if a.no_brand else br.load(found, problems)
    problems = build.check(doc, source, problems, a.keep_example)
    for level, line, text in problems:
        print(f"{level}: " + (f"line {line}: " if line else "") + text)
    errors = sum(1 for p in problems if p[0] == "error")
    if errors:
        print(f"no PDF: correct the {errors} error(s) above, then run the command again")
        return 1
    page = build.page(doc, source, brand)
    if a.output:
        out = Path(a.output)
    elif in_src:
        out = source.parent.parent / (source.stem + ".pdf")
    else:
        out = source.with_suffix(".pdf")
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
        numbers = {} if error or 'class="contents"' not in page else browser.pages(out)
        if numbers:
            # A second time, now that the page of each title is known.
            file.write_text(build.page(doc, source, brand, numbers), encoding="utf-8")
            error = browser.print_pdf(exe, file, out.resolve())
    if error:
        return fail(error)
    settings = build.settings(doc, source, brand)
    template = build.templates()[doc.meta["template"]]
    kind = settings.get("type") or template["type"].get(settings.get("lang", "en"), template["type"]["en"])
    meta.stamp(out, doc, brand, kind, meta.fingerprint(source, doc, brand))
    used = ""
    if brand and found == kept:
        used = f", brand of the copy in {source.parent / 'brand'}"
    elif brand:
        used = f", brand of {found}"
        if in_src and not a.output:
            br.keep(found, kept.parent)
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


def cmd_status(a):
    source, error = source_of(a.file)
    if error:
        return fail(error)
    out = Path(a.output) if a.output else (source.parent.parent if source.resolve().parent.name == "src" else source.parent) / (source.stem + ".pdf")
    if not out.is_file():
        print(f"no PDF yet: run `td.py pdf {a.file}`")
        return 1
    found = meta.read(out)
    if not found:
        print(f"{out} was not made by this tool, or by an older version: run `td.py pdf {a.file}` to make it again")
        return 1
    doc = md.read(source.read_text(encoding="utf-8"))
    kept = source.resolve().parent / "brand" / "brand.json"
    path = br.find(source.resolve().parent) or (kept if kept.is_file() else None)
    brand = {} if a.no_brand else br.load(Path(a.brand) if a.brand else path, [])
    if found.get("source") == meta.fingerprint(source, doc, brand):
        print(f"{out} is up to date with {source}, made by tech-docs {found.get('version', '?')}")
        return 0
    print(f"{out} is older than its sources: the Markdown file, a figure or the brand changed. Run `td.py pdf {a.file}`")
    return 1


def cmd_templates(a):
    for name, t in build.templates().items():
        print(f"{name:<11} {t['for']}. Cover: {t['cover']}. Start: td.py new {name} FOLDER")
    print("covers      " + ", ".join(build.COVERS) + ", none. Choose with the `cover` key of the header")
    print("settings    " + ", ".join(br.KEYS) + ". In brand.json for every document, or in the header for one")
    return 0


def fail(text):
    print(f"error: {text}")
    return 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="td.py", description="From a document in Markdown to a PDF.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("new", help="copy the example of a template")
    s.add_argument("template")
    s.add_argument("folder")
    s.set_defaults(f=cmd_new)
    s = sub.add_parser("pdf", help="check the document, then write the PDF")
    s.add_argument("file")
    s.add_argument("-o", "--output")
    s.add_argument("--brand", help="a brand.json file, in place of the one found near the document")
    s.add_argument("--no-brand", action="store_true", help="ignore brand.json")
    s.add_argument("--html", help=argparse.SUPPRESS)
    s.add_argument("--keep-example", action="store_true", help=argparse.SUPPRESS)
    s.set_defaults(f=cmd_pdf)
    s = sub.add_parser("brand", help="write brand.json")
    s.add_argument("--file", default="brand.json")
    for key in br.KEYS:
        s.add_argument("--" + key.replace("_", "-"), dest=key)
    s.set_defaults(f=cmd_brand)
    s = sub.add_parser("status", help="say if the PDF is up to date with its sources")
    s.add_argument("file")
    s.add_argument("-o", "--output", help="the PDF, when it is not at its usual place")
    s.add_argument("--brand")
    s.add_argument("--no-brand", action="store_true")
    s.set_defaults(f=cmd_status)
    s = sub.add_parser("templates", help="list the templates and the cover pages")
    s.set_defaults(f=cmd_templates)
    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
