"""The brand of a company: one optional file, brand.json."""
import base64
import json
import re
from pathlib import Path

COVERS = ("band", "bottom", "centered", "classic")
# Every setting, and what its value must be. A setting works in brand.json and in the header of a document.
KEYS = {
    "name": "text", "logo": "file", "color": "color", "font_title": "font", "font_text": "font",
    "confidentiality": "text", "footer": "text", "contact": "text", "paper": ("A4", "Letter"),
    "cover": COVERS + ("none",), "lang": ("en", "fr"), "type": "text",
    "text_size": (8, 12), "margin": (10, 30), "logo_size": (5, 30),
    "numbering": "yes", "contents": ("yes", "short", "no"), "contents_depth": (1, 5), "new_page": "yes", "justify": "yes", "tables": ("grid", "lines", "plain"),
    "header_left": "text", "header_right": "text", "footer_left": "text", "footer_right": "text",
    "watermark": "text",
}
YES = {"yes": "yes", "true": "yes", "on": "yes", "no": "no", "false": "no", "off": "no"}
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
    for key in data:
        if key not in KEYS:
            problems.append(("warning", 0, f"unknown key `{key}` in {path.name}, it is not used"))
    return settle(data, path.parent, path.name, 0, problems)


def settle(data, folder, where, line, problems):
    """Raw values -> checked settings. A file path starts at `folder`. A fault goes to `problems`."""
    out = {}

    def bad(text):
        problems.append(("error", line, text))

    for key, kind in KEYS.items():
        value = data.get(key)
        if value in (None, ""):
            continue
        value = str(value).strip()
        if kind == "color":
            if not re.match(r"#[0-9a-fA-F]{6}$", value):
                bad(f"`{key}` in {where} must look like #0b5fff")
                continue
        elif kind == "yes":
            if value.lower() not in YES:
                bad(f"`{key}` in {where} must be yes or no")
                continue
            value = YES[value.lower()]
        elif isinstance(kind, tuple) and isinstance(kind[0], int):
            try:
                value = float(value)
            except ValueError:
                value = None
            if value is None or not kind[0] <= value <= kind[1]:
                bad(f"`{key}` in {where} must be a number from {kind[0]} to {kind[1]}")
                continue
        elif isinstance(kind, tuple):
            match = [k for k in kind if k.lower() == value.lower()]
            if not match:
                bad(f"`{key}` in {where} must be one of " + ", ".join(kind))
                continue
            value = match[0]
        elif kind == "file" or (kind == "font" and Path(value).suffix.lower() in FONT):
            file = (Path(folder) / value).resolve()
            if not file.is_file():
                bad(f"`{key}` in {where}: no file {value}")
                continue
            if kind == "file" and file.suffix.lower() not in MIME:
                bad(f"`{key}` in {where} must be an SVG, PNG or JPEG file")
                continue
            value = file
        out[key] = value
    if "color" in out and luminance(out["color"]) > 0.6:
        problems.append(("warning", line, f"the colour {out['color']} is pale: a rule in this colour is hard to see on white"))
    return out


def keep(path, folder):
    """Copy brand.json and its files into `folder`, so that the folder of a document works when it moves alone."""
    path, folder = Path(path), Path(folder)
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        folder.mkdir(exist_ok=True)
        for key, kind in KEYS.items():
            value = data.get(key)
            if kind in ("file", "font") and value and (path.parent / str(value)).is_file():
                file = path.parent / str(value)
                (folder / file.name).write_bytes(file.read_bytes())
                data[key] = file.name
        (folder / "brand.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, ValueError):
        pass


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
