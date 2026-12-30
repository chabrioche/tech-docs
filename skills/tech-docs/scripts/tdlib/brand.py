"""The brand of a company: one optional file, brand.json."""
import base64
import json
import re
from pathlib import Path

KEYS = ("name", "logo", "color", "font_title", "font_text", "confidentiality", "footer", "contact", "paper")
MIME = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif",
        ".webp": "image/webp"}
FONT = {".woff2": "woff2", ".woff": "woff", ".ttf": "truetype", ".otf": "opentype"}


def find(folder):
    """The brand.json of this folder, or of the nearest folder above it."""
    folder = Path(folder).resolve()
    for d in [folder, *folder.parents]:
        if (d / "brand.json").is_file():
            return d / "brand.json"
    return None


def load(path, problems):
    """brand.json -> dict. Every key is optional. A fault goes to `problems`."""
    if path is None:
        return {}
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        problems.append(("error", 0, f"{path.name} is not valid JSON: {e}"))
        return {}
    if not isinstance(data, dict):
        problems.append(("error", 0, f"{path.name} must be one JSON object"))
        return {}
    brand = {}
    for key, value in data.items():
        if key not in KEYS:
            problems.append(("warning", 0, f"unknown key `{key}` in {path.name}, it is not used"))
        elif value not in (None, ""):
            brand[key] = str(value)
    if "color" in brand and not re.match(r"#[0-9a-fA-F]{6}$", brand["color"]):
        problems.append(("error", 0, f"`color` in {path.name} must look like #0b5fff"))
        del brand["color"]
    if brand.get("paper", "A4").lower() not in ("a4", "letter"):
        problems.append(("error", 0, f"`paper` in {path.name} must be A4 or Letter"))
        del brand["paper"]
    for key in ("logo", "font_title", "font_text"):
        if key not in brand:
            continue
        file = (path.parent / brand[key]).resolve()
        if key == "logo" or Path(brand[key]).suffix.lower() in FONT:
            if not file.is_file():
                problems.append(("error", 0, f"`{key}` in {path.name}: no file {brand[key]}"))
                del brand[key]
            elif key == "logo" and file.suffix.lower() not in MIME:
                problems.append(("error", 0, f"`logo` in {path.name} must be an SVG, PNG or JPEG file"))
                del brand[key]
            else:
                brand[key] = file
    if "color" in brand and luminance(brand["color"]) > 0.6:
        problems.append(("warning", 0, f"the colour {brand['color']} is pale: a rule in this colour is hard to see on white"))
    return brand


def luminance(color):
    r, g, b = (int(color[i:i + 2], 16) / 255 for i in (1, 3, 5))
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def on(color):
    """Black or white, the one that reads better on this colour."""
    return "#111111" if luminance(color) > 0.35 else "#ffffff"


def tint(color, part=0.15):
    """The colour mixed with white."""
    return "#" + "".join(f"{round(255 - (255 - int(color[i:i + 2], 16)) * part):02x}" for i in (1, 3, 5))


def data_uri(file):
    file = Path(file)
    return f"data:{MIME[file.suffix.lower()]};base64,{base64.b64encode(file.read_bytes()).decode()}"
