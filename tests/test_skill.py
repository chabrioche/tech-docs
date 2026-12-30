"""Checks of the files of the skill. Standard library only."""

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "tech-docs"
ASSETS = SKILL / "assets"
REFERENCES = SKILL / "references"
TEMPLATES = json.loads((ASSETS / "templates.json").read_text(encoding="utf-8"))
SECTIONS = ["Best for", "Header", "Structure", "How to write", "Anti-patterns", "Check list", "Example"]
COVERS = {"band", "bottom", "centered", "classic"}


class SkillFile(unittest.TestCase):
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_header_is_read_by_every_agent(self):
        header = self.text.split("---")[1].strip().splitlines()
        self.assertEqual(header[0], "name: tech-docs")
        self.assertTrue(header[1].startswith("description: "))
        self.assertEqual(len(header), 2)
        description = header[1][len("description: "):]
        # A colon and a space in the value break the YAML header on GitHub.
        self.assertNotIn(": ", description)
        self.assertLessEqual(len(description), 1024)

    def test_it_stays_short_for_small_models(self):
        self.assertLessEqual(len(self.text.splitlines()), 170)

    def test_links_go_to_files_that_exist(self):
        for folder, text in [(SKILL, self.text)] + [(f.parent, f.read_text(encoding="utf-8")) for f in REFERENCES.glob("*.md")]:
            for link in re.findall(r"\]\(([^)#]+?\.(?:md|svg|json|py))\)", text):
                if not link.startswith("http") and "/" in link or link.endswith(".md"):
                    with self.subTest(link=link):
                        self.assertTrue((folder / link).is_file(), link)

    def test_each_template_is_in_the_table(self):
        for name, t in TEMPLATES.items():
            with self.subTest(template=name):
                row = next(line for line in self.text.splitlines() if line.startswith("|") and f"| `{name}` |" in line)
                self.assertIn(f"references/template-{name}.md", row)
                self.assertIn(f"`{t['cover']}`", row)


class Templates(unittest.TestCase):
    def test_each_template_has_its_files(self):
        for name, t in TEMPLATES.items():
            with self.subTest(template=name):
                for file in (ASSETS / f"example-{name}.md", ASSETS / f"template-{name}.css", REFERENCES / f"template-{name}.md"):
                    self.assertTrue(file.is_file(), file.name)
                self.assertIn(t["cover"], COVERS)
                self.assertEqual(set(t["type"]), {"en", "fr"})

    def test_no_file_without_a_template(self):
        for file in list(ASSETS.glob("template-*.css")) + list(ASSETS.glob("example-*.md")) + list(REFERENCES.glob("template-*.md")):
            with self.subTest(file=file.name):
                self.assertIn(file.stem.split("-", 1)[1], TEMPLATES)

    def test_references_have_the_same_sections(self):
        for name in TEMPLATES:
            with self.subTest(template=name):
                text = (REFERENCES / f"template-{name}.md").read_text(encoding="utf-8")
                self.assertEqual(re.findall(r"(?m)^## (.+)$", text), SECTIONS)

    def test_each_cover_has_its_style(self):
        css = (ASSETS / "base.css").read_text(encoding="utf-8")
        for cover in COVERS:
            self.assertIn(f".cv-{cover} ", css)

    def test_figures_of_the_examples_exist_and_load_nothing(self):
        used = set()
        for name in TEMPLATES:
            text = (ASSETS / f"example-{name}.md").read_text(encoding="utf-8")
            for file in re.findall(r"(?m)^!\[.*\]\((.+?)\)$", text):
                used.add(file)
                self.assertTrue((ASSETS / file).is_file(), file)
        for file in ASSETS.glob("*.svg"):
            with self.subTest(file=file.name):
                self.assertIn(file.name, used, "a figure that no example uses")
                svg = file.read_text(encoding="utf-8")
                self.assertNotRegex(svg, r"<script|https?://(?!www\.w3\.org)")

    def test_styles_use_known_values_only(self):
        known = {"acc", "on_acc", "tint", "paper", "page_w", "page_h", "head_left", "head_right", "foot_left",
                 "page_label", "sans", "serif"}
        for file in ASSETS.glob("*.css"):
            with self.subTest(file=file.name):
                css = file.read_text(encoding="utf-8")
                self.assertLessEqual(set(re.findall(r"\{\{(\w+)\}\}", css)), known)
                self.assertNotRegex(css, r"@import|url\(", "a style loads nothing")

    def test_the_mathematics_is_in_the_skill(self):
        katex = ASSETS / "katex"
        css = (katex / "katex.min.css").read_text(encoding="utf-8")
        for font in re.findall(r"url\(fonts/([^)]+)\)", css):
            self.assertTrue((katex / "fonts" / font).is_file(), font)
        self.assertTrue((katex / "katex.min.js").is_file())
        self.assertTrue((katex / "LICENSE").is_file())


class NoFigure(unittest.TestCase):
    """A figure is not the job of this skill: it holds no drawing, and its examples show none."""

    def test_the_skill_has_no_image(self):
        images = [f.name for f in SKILL.rglob("*") if f.suffix.lower() in (".svg", ".png", ".jpg", ".jpeg", ".gif")]
        self.assertEqual(images, [])

    def test_the_examples_have_no_figure(self):
        for file in ASSETS.glob("example-*.md"):
            with self.subTest(file=file.name):
                self.assertNotRegex(file.read_text(encoding="utf-8"), r"(?m)^!\[")


class Examples(unittest.TestCase):
    """examples/<template>/ has its PDF files at the root, and everything else in src/."""

    def test_each_template_has_its_example_folder(self):
        brand = next((ROOT / "examples").glob("*/brand.json")).parent.name
        for name in TEMPLATES:
            with self.subTest(template=name):
                folder = ROOT / "examples" / name
                self.assertEqual(sorted(f.name for f in folder.iterdir()), sorted([f"{name}.pdf", f"{name}-{brand}.pdf", "src"]))
                source = (folder / "src" / f"{name}.md").read_text(encoding="utf-8")
                self.assertIn(f"template: {name}\n", source)
                for file in re.findall(r"(?m)^!\[.*\]\((.+?)\)$", source):
                    self.assertTrue((folder / "src" / file).is_file(), file)

    def test_the_examples_show_the_contents_and_the_settings(self):
        for name in TEMPLATES:
            with self.subTest(template=name):
                source = (ROOT / "examples" / name / "src" / f"{name}.md").read_text(encoding="utf-8")
                self.assertTrue(TEMPLATES[name].get("toc") or "\ncontents: yes\n" in source, "the example has its contents")
        folder = ROOT / "examples" / "custom"
        self.assertEqual(sorted(f.name for f in folder.iterdir()), ["custom.pdf", "src"])
        header = (folder / "src" / "custom.md").read_text(encoding="utf-8").split("---")[1]
        for key in ("cover", "type", "color", "font_title", "tables", "watermark", "header_left", "footer_right"):
            self.assertIn(f"\n{key}: ", header)

    def test_the_readme_lists_every_setting(self):
        sys.path.insert(0, str(SKILL / "scripts"))
        from tdlib import brand
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for key in brand.KEYS:
            with self.subTest(setting=key):
                self.assertIn(f"`{key}`", text)
                self.assertIn(f"`{key}`", (REFERENCES / "settings.md").read_text(encoding="utf-8"))

    def test_the_readme_files_show_files_that_exist(self):
        for readme in (ROOT / "README.md", ROOT / "examples" / "README.md"):
            text = readme.read_text(encoding="utf-8")
            for link in re.findall(r'(?:src|href)="([^"]+)"', text) + re.findall(r"\]\(([^)]+)\)", text):
                if not link.startswith(("http", "#")):
                    with self.subTest(link=link):
                        self.assertTrue((readme.parent / link).exists(), link)


if __name__ == "__main__":
    unittest.main()
