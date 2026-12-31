"""Checks of the tool td.py. Standard library only. The PDF tests need a browser, and are skipped without one."""

import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "tech-docs" / "scripts"
ASSETS = ROOT / "skills" / "tech-docs" / "assets"
sys.path.insert(0, str(SCRIPTS))
import td  # noqa: E402
from tdlib import brand as br, browser, build, md, meta  # noqa: E402

TEMPLATES = list(build.templates())
HEAD = "---\ntemplate: note\ntitle: A test\n---\n\n**Summary**\n\nText.\n\n**Decisions**\n\n- One\n\n## First\n\n"


def run(*args):
    out = io.StringIO()
    with redirect_stdout(out):
        code = td.main([str(a) for a in args])
    return code, out.getvalue()


def problems(text, folder=None):
    with tempfile.TemporaryDirectory() as tmp:
        file = Path(folder or tmp) / "doc.md"
        file.write_text(text, encoding="utf-8")
        return build.check(md.read(text), file)


class Reader(unittest.TestCase):
    def test_header(self):
        doc = md.read('---\ntemplate: note\ntitle: "A: b"\nnumber: X-1\n---\n\nText.\n')
        self.assertEqual(doc.meta, {"template": "note", "title": "A: b", "number": "X-1"})
        self.assertEqual(doc.problems, [])

    def test_blocks(self):
        doc = md.read(HEAD + "Table: A caption.\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n\n$$x = 1$$\n\n"
                      "![A caption](a.svg)\n\n> A note\n\n```\ncode\n```\n\n1. one\n2. two\n")
        self.assertEqual([b[0] for b in doc.blocks],
                         ["label", "p", "label", "list", "h", "table", "eq", "fig", "note", "code", "list"])
        self.assertEqual(doc.blocks[5][2], ("A caption.", ["A", "B"], [["1", "2"]]))
        self.assertEqual(doc.blocks[7][2], ("A caption", "a.svg"))

    def test_inline(self):
        maths = []
        out = md.inline("a **b** *c* `x<y` $R_1$ [l](https://a.example) 2 < 3", maths)
        self.assertEqual(out, 'a <strong>b</strong> <em>c</em> <code>x&lt;y</code> <span class="tex" data-n="0"></span> '
                              '<a href="https://a.example">l</a> 2 &lt; 3')
        self.assertEqual(maths, ["R_1"])

    def test_a_price_is_not_mathematics(self):
        maths = []
        md.inline("It costs $ 5 and $ 6.", maths)
        self.assertEqual(maths, [])


class Checks(unittest.TestCase):
    def errors(self, text):
        return [p[2] for p in problems(text) if p[0] == "error"]

    def test_a_good_document_has_no_fault(self):
        self.assertEqual(problems(HEAD + "Text.\n"), [])

    def test_each_fault_is_found(self):
        cases = {
            "no header": ("## A\n\nText.\n", "must start with a header"),
            "no template": (HEAD.replace("template: note\n", ""), "needs a `template` key"),
            "unknown template": (HEAD.replace("note", "book"), "unknown template"),
            "no title": (HEAD.replace("title: A test\n", ""), "needs a `title` key"),
            "unknown cover": (HEAD.replace("title", "cover: big\ntitle"), "`cover` in the header must be one of"),
            "unknown lang": (HEAD.replace("title", "lang: de\ntitle"), "`lang` in the header must be one of"),
            "title line": (HEAD + "# Title\n", "no `# Title` line"),
            "missing figure": (HEAD + "![A caption](nothing.svg)\n", "no file nothing.svg"),
            "figure on the web": (HEAD + "![A caption](https://a.example/a.png)\n", "not a web address"),
            "html": (HEAD + "<div>text</div>\n", "HTML is not read"),
            "open code": (HEAD + "```\ncode\n", "no closing ```"),
            "open equation": (HEAD + "$$x = 1\n", "no closing `$$`"),
            "no front": ("---\ntemplate: note\ntitle: A\n---\n\n## A\n\nText.\n", "labelled blocks"),
            "no section": ("---\ntemplate: note\ntitle: A\n---\n\n**Summary**\n\nA\n\n**Decisions**\n\nB\n", "at least 1 section"),
        }
        for name, (text, words) in cases.items():
            with self.subTest(fault=name):
                self.assertTrue(any(words in e for e in self.errors(text)), self.errors(text))

    def test_short_names_are_followed(self):
        table = "| Action | What |\n| --- | --- |\n| A-01 | One |\n| A-02 | Two |\n"
        self.assertEqual(problems(HEAD + table + "\nDo A-02 first. See RS-485 and DN-031.\n"), [])
        found = problems(HEAD + table + "\nDo A-03 first.\n")
        self.assertEqual([p[0] for p in found], ["warning"])
        self.assertIn("`A-03` is in the text", found[0][2])
        self.assertIn("A-01, A-02", found[0][2])
        found = problems(HEAD + table + "| A-02 | Three |\n")
        self.assertEqual([p[0] for p in found], ["warning"])
        self.assertIn("`A-02` is on two rows", found[0][2])
        # A title defines a name too, and a table that links two names can repeat one.
        link = "### TC-01 One\n\n### TC-02 Two\n\n| Requirement | Test |\n| --- | --- |\n| REQ-01 | TC-01 |\n| REQ-01 | TC-02 |\n"
        self.assertEqual(problems(HEAD + link), [])
        self.assertIn("`TC-03` is in the text", problems(HEAD + link + "| REQ-02 | TC-03 |\n")[0][2])

    def test_the_text_of_the_example_is_found(self):
        example = (ASSETS / "example-note.md").read_text(encoding="utf-8")
        source = ASSETS / "example-note.md"
        self.assertEqual(build.check(md.read(example), source), [], "the example itself is good")
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "a" / "src" / "a.md"
            self.assertEqual(run("new", "note", Path(tmp) / "a")[0], 0)
            found = build.check(md.read(copy.read_text(encoding="utf-8")), copy)
        self.assertTrue(found and all("still the text of the example" in p[2] for p in found), found)


class Brand(unittest.TestCase):
    def test_colours(self):
        self.assertEqual(br.on("#111111"), "#ffffff")
        self.assertEqual(br.on("#ffd800"), "#111111")
        self.assertEqual(br.tint("#000000", 0.2), "#cccccc")

    def test_faults_of_a_brand_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "brand.json"
            file.write_text(json.dumps({"name": "A", "color": "red", "logo": "no.svg", "paper": "A3", "size": 1}))
            found = []
            brand = br.load(file, found)
            self.assertEqual(brand, {"name": "A"})
            text = " ".join(p[2] for p in found)
            for words in ("`color`", "no file no.svg", "`paper`", "unknown key `size`"):
                self.assertIn(words, text)

    def test_the_brand_is_found_in_a_folder_above(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a" / "b").mkdir(parents=True)
            (Path(tmp) / "brand.json").write_text("{}")
            self.assertEqual(br.find(Path(tmp) / "a" / "b"), (Path(tmp) / "brand.json").resolve())

    def test_the_command_writes_and_keeps_the_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "brand.json"
            self.assertEqual(run("brand", "--file", file, "--name", "A", "--color", "#fa500f")[0], 0)
            self.assertEqual(run("brand", "--file", file, "--footer", "B")[0], 0)
            self.assertEqual(json.loads(file.read_text()), {"name": "A", "color": "#fa500f", "footer": "B"})
            self.assertEqual(run("brand", "--file", Path(tmp) / "other.json")[0], 1, "no value, no file")
            self.assertFalse((Path(tmp) / "other.json").exists())


class Pages(unittest.TestCase):
    def page(self, name, brand):
        source = ASSETS / f"example-{name}.md"
        doc = md.read(source.read_text(encoding="utf-8"))
        self.assertEqual(build.check(doc, source), [])
        return build.page(doc, source, brand)

    def test_each_example_makes_a_page(self):
        for name in TEMPLATES:
            with self.subTest(template=name):
                page = self.page(name, {})
                self.assertNotIn("{{", page)
                self.assertIn('class="cover cv-', page)
                self.assertNotIn("#fa500f", page)
                self.assertNotRegex(page, r'(src|href)="https?://')

    def test_the_brand_changes_the_colour_and_the_lines_only(self):
        brand = {"name": "Tramontane", "color": "#fa500f", "confidentiality": "Internal", "footer": "A legal line",
                 "font_title": "Some Font", "paper": "Letter"}
        plain, page = self.page("datasheet", {}), self.page("datasheet", brand)
        for words in ("#fa500f", "Tramontane", "Internal", "A legal line", "'Some Font'", "size: Letter"):
            self.assertIn(words, page)
        body = lambda p: p.split("</section>", 1)[1]  # noqa: E731
        self.assertEqual(body(plain), body(page), "the text after the cover page is the same")

    def test_numbers_are_added(self):
        page = self.page("datasheet", {})
        for words in ('<h2 id="s1">1. Description</h2>', "<strong>Table 1.</strong>", '<span class="eqn">(1)</span>'):
            self.assertIn(words, page)

    def test_a_manual_has_its_contents_and_a_report_its_results(self):
        manual = self.page("manual", {})
        self.assertIn('<section class="contents">', manual)
        self.assertIn('<a href="#s4"><span>4. Troubleshooting</span><i></i><b></b></a>', manual)
        self.assertNotIn("h2 { break-before: page;", manual, "short sections: no page that is almost empty")
        self.assertIn("h2 { break-before: page;", self.page("manual", {"new_page": "yes"}))
        long = md.read((ROOT / "examples" / "manual" / "src" / "manual.md").read_text(encoding="utf-8"))
        self.assertTrue(build.long_sections(long), "long sections: each one starts on a new page")
        self.assertIn('<h2 id="s4">4. Troubleshooting</h2>', manual)
        note = self.page("note", {})
        self.assertNotIn('class="contents"', note)
        self.assertNotIn("h2 { break-before: page;", note)
        self.assertIn('<td class="pass">Pass</td>', self.page("report", {}))
        self.assertIn("<span>Tested by</span>", self.page("report", {}))

    def test_a_plan_has_cells_to_fill_in_and_its_own_words(self):
        plan = self.page("plan", {})
        self.assertIn("<td></td>", plan)
        self.assertIn('<h3 id="s4_1">4.1 TC-01 Start time</h3>', plan)
        self.assertIn("<span>Prepared by</span>", plan)
        incident = self.page("incident", {})
        self.assertIn("<span>Incident</span>", incident)
        self.assertNotIn('class="contents"', incident)
        for name in ("integration", "interface", "design"):
            self.assertIn('<section class="contents">', self.page(name, {}))

    def test_a_table_never_cuts_a_short_name(self):
        rows = "| Name | Text |\n| --- | --- |\n| FM-01 | See `TC-02`, GH-FW-012 and [read-only](FM-03.html) |\n"
        page = build.page(md.read(HEAD + rows), Path("a.md"), {})
        for name in ("FM-01", "TC-02", "GH-FW-012"):
            self.assertIn(f'<span class="name">{name}</span>', page)
        self.assertIn('href="FM-03.html"', page)
        self.assertNotIn('<span class="name">read', page)
        self.assertIn(".name { white-space: nowrap; }", page)

    def test_a_figure_of_the_user_gets_its_number(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "a.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="50"/>')
            source = Path(tmp) / "a.md"
            doc = md.read(HEAD + "![A caption](a.svg)\n")
            self.assertEqual(build.check(doc, source), [])
            self.assertIn("<strong>Figure 1.</strong> A caption", build.page(doc, source, {}))

    def settings(self, lines, brand=None):
        source = ASSETS / "example-report.md"
        text = source.read_text(encoding="utf-8").replace("---\n", "---\n" + lines, 1)
        doc = md.read(text)
        self.assertEqual(build.check(doc, source), [])
        return build.page(doc, source, brand or {})

    def test_the_settings_of_the_header(self):
        page = self.settings("cover: none\ntype: Qualification report\ntext_size: 11\nmargin: 25\nnumbering: no\n"
                             "contents: short\nnew_page: no\njustify: no\ntables: plain\nwatermark: Draft\n"
                             "header_left: {number} for {name}\nfooter_right: {page} / {pages}\nfooter_left: none\n")
        for words in ("Qualification report", "html { font-size: 11pt; }", "margin-left: 25mm", '<div class="toc">',
                      '<h2 id="s3">Results</h2>', "text-align: left", "td { border: 0; }", '<div class="wm"><span>Draft</span>',
                      '@top-left { content: "SB4-TR-012 for "; }', '@bottom-right { content: counter(page) " / " counter(pages); }',
                      '@bottom-left { content: ""; }'):
            self.assertIn(words, page)
        self.assertNotIn('class="cover', page)
        self.assertNotIn("h2 { break-before: page;", page)

    def test_the_contents_get_the_page_of_each_title(self):
        source = ASSETS / "example-report.md"
        doc = md.read(source.read_text(encoding="utf-8"))
        page = build.page(doc, source, {}, {"s3": 4, "s3_1": 5})
        self.assertIn('<a href="#s3"><span>3. Results</span><i></i><b>4</b></a>', page)
        self.assertIn('<li class="l3"><a href="#s3_1"><span>3.1 Output voltage</span><i></i><b>5</b></a>', page)
        self.assertIn('<h3 id="s3_1">3.1 Output voltage</h3>', page)

    def test_the_header_wins_over_the_brand(self):
        brand = {"color": "#fa500f", "cover": "band", "tables": "lines"}
        self.assertIn("cv-band", self.settings("", brand))
        page = self.settings("color: #0b5fff\ncover: centered\n", brand)
        self.assertIn("cv-centered", page)
        self.assertIn("#0b5fff", page)
        self.assertNotIn("#fa500f", page)

    def test_a_wrong_setting_is_an_error(self):
        for line, words in (("text_size: 40", "a number from 8 to 12"), ("tables: round", "must be one of grid, lines, plain"),
                            ("numbering: maybe", "must be yes or no"), ("color: orange", "must look like #0b5fff"),
                            ("logo: nothing.svg", "no file nothing.svg")):
            with self.subTest(line=line):
                found = problems(HEAD.replace("title", line + "\ntitle"))
                self.assertTrue(any(words in p[2] for p in found), found)

    def test_titles_go_five_levels_deep(self):
        text = HEAD + "### B\n\n#### C\n\n##### D\n\n###### E\n\n#### F\n\n## G\n\n### H\n"
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "a.md"
            doc = md.read(text)
            self.assertEqual(build.check(doc, source), [])
            page = build.page(doc, source, {"contents": "yes", "contents_depth": 5.0}, {"s1_1_1_1_1": 3})
            for words in ('<h3 id="s1_1">1.1 B</h3>', '<h4 id="s1_1_1">1.1.1 C</h4>', '<h5 id="s1_1_1_1">1.1.1.1 D</h5>',
                          '<h6 id="s1_1_1_1_1">1.1.1.1.1 E</h6>', '<h4 id="s1_1_2">1.1.2 F</h4>', '<h3 id="s2_1">2.1 H</h3>',
                          '<li class="l6"><a href="#s1_1_1_1_1"><span>1.1.1.1.1 E</span><i></i><b>3</b></a>'):
                self.assertIn(words, page)
            page = build.page(doc, source, {"contents": "yes"})
            self.assertIn('href="#s1_1"', page)
            self.assertNotIn('href="#s1_1_1"', page)

    def test_french_words(self):
        source = ASSETS / "example-note.md"
        doc = md.read(source.read_text(encoding="utf-8"))
        doc.meta["lang"] = "fr"
        page = build.page(doc, source, {})
        self.assertIn('" sur " counter(pages)', page)
        self.assertIn("Note technique", page)


class Commands(unittest.TestCase):
    def test_new_makes_the_folder_of_the_document(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "docs" / "th12"
            code, out = run("new", "datasheet", folder)
            self.assertEqual(code, 0, out)
            self.assertEqual([f.name for f in folder.iterdir()], ["src"])
            self.assertEqual([f.name for f in (folder / "src").iterdir()], ["th12.md"])
            self.assertEqual(run("new", "datasheet", folder)[0], 1, "it does not write over a folder")
            self.assertEqual(run("new", "book", Path(tmp) / "b")[0], 1)
            self.assertEqual(td.source_of(folder), (folder / "src" / "th12.md", None))
            self.assertEqual(td.source_of(folder / "src" / "th12.md")[0], folder / "src" / "th12.md")
            self.assertIn("no file or folder", td.source_of(Path(tmp) / "nothing")[1])

    def test_pdf_stops_on_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "a.md"
            file.write_text(HEAD + "![A caption](nothing.svg)\n")
            code, out = run("pdf", file)
            self.assertEqual(code, 1)
            self.assertIn("error: line 16: no file nothing.svg", out)
            self.assertIn("no PDF", out)
            self.assertFalse(file.with_suffix(".pdf").exists())

    def test_templates(self):
        code, out = run("templates")
        self.assertEqual(code, 0)
        for name in TEMPLATES:
            self.assertIn(name, out)

    def test_the_tool_runs_from_a_shell(self):
        done = subprocess.run([sys.executable, str(SCRIPTS / "td.py"), "templates"], capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr), (0, ""))


@unittest.skipUnless(browser.find(), "needs Chrome, Chromium or Edge")
class Pdf(unittest.TestCase):
    def test_each_example_makes_a_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in TEMPLATES:
                with self.subTest(template=name):
                    out = Path(tmp) / f"{name}.pdf"
                    code, text = run("pdf", ASSETS / f"example-{name}.md", "-o", out, "--no-brand")
                    self.assertEqual(code, 0, text)
                    self.assertEqual(out.read_bytes()[:5], b"%PDF-")
                    self.assertGreater(out.stat().st_size, 20000)

    def test_the_pdf_goes_to_the_root_of_the_folder_and_the_brand_stays_with_it(self):
        brand = next((ROOT / "examples").glob("*/brand.json"))
        with tempfile.TemporaryDirectory() as tmp:
            company = Path(tmp) / "company"
            folder = company / "docs" / "dn31"
            self.assertEqual(run("new", "note", folder)[0], 0)
            for file in brand.parent.iterdir():
                (company / file.name).write_bytes(file.read_bytes())
            code, text = run("pdf", folder, "--keep-example")
            self.assertEqual(code, 0, text)
            self.assertEqual(sorted(f.name for f in folder.iterdir()), ["dn31.pdf", "src"])
            self.assertEqual((folder / "dn31.pdf").read_bytes()[:5], b"%PDF-")
            kept = folder / "src" / "brand"
            self.assertTrue((kept / "brand.json").is_file() and (kept / "logo.svg").is_file())
            # The folder moves alone: the copy of the brand is used.
            moved = Path(tmp) / "moved"
            folder.rename(moved)
            code, text = run("pdf", moved / "src" / "dn31.md", "--keep-example")
            self.assertEqual(code, 0, text)
            self.assertIn("brand of the copy", text)
            self.assertNotIn("error", text)
            self.assertTrue((moved / "dn31.pdf").is_file())

    def test_the_pages_of_the_titles_are_read_from_the_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "a.pdf"
            self.assertEqual(run("pdf", ASSETS / "example-manual.md", "-o", out, "--no-brand")[0], 0)
            pages = browser.pages(out)
            self.assertEqual(sorted(pages), ["s1", "s2", "s3", "s4"])
            self.assertEqual(pages["s1"], 3, "after the cover page and the contents")
            self.assertEqual(pages["s4"], 4, "the sections are short: they follow each other")
            self.assertEqual(browser.pages(Path(tmp) / "nothing.pdf"), {})

    def test_the_pdf_has_its_metadata_and_status_follows_the_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "dn31"
            self.assertEqual(run("new", "note", folder)[0], 0)
            self.assertIn("no PDF yet", run("status", folder)[1])
            self.assertEqual(run("pdf", folder, "--keep-example")[0], 0)
            data = (folder / "dn31.pdf").read_bytes()
            self.assertTrue(data.rstrip().endswith(b"%%EOF"))
            for words in (b"/Creator <FEFF" + "tech-docs".encode("utf-16-be").hex().upper().encode(), b"/TDVersion (", b"/TDSource (",
                          b"/TDNumber <FEFF", b"/Author <FEFF", b"/Prev "):
                self.assertIn(words, data)
            self.assertEqual(sorted(meta.read(folder / "dn31.pdf")), ["source", "version"])
            code, text = run("status", folder)
            self.assertEqual(code, 0, text)
            self.assertIn("is up to date", text)
            source = folder / "src" / "dn31.md"
            source.write_text(source.read_text(encoding="utf-8").replace("revision:", "revision: 9"), encoding="utf-8")
            source.write_text(source.read_text(encoding="utf-8") + "\nOne more line.\n", encoding="utf-8")
            code, text = run("status", folder)
            self.assertEqual(code, 1, text)
            self.assertIn("is older than its sources", text)

    def test_a_pdf_from_elsewhere_has_no_metadata_of_the_tool(self):
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "a.pdf"
            file.write_bytes(b"%PDF-1.4\n%%EOF\n")
            self.assertEqual(meta.read(file), {})
            self.assertEqual(meta.read(Path(tmp) / "nothing.pdf"), {})

    def test_a_pdf_with_the_brand_of_the_examples(self):
        brand = next((ROOT / "examples").glob("*/brand.json"))
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "a.pdf"
            code, text = run("pdf", ASSETS / "example-note.md", "-o", out, "--brand", brand)
            self.assertEqual(code, 0, text)
            self.assertIn("brand of", text)
            if shutil.which("pdffonts"):
                fonts = subprocess.run(["pdffonts", str(out)], capture_output=True, text=True).stdout
                self.assertIn("SpaceGrotesk", fonts.replace(" ", ""))


if __name__ == "__main__":
    unittest.main()
