"""The metadata of the PDF: what the document is, which tool made it, and from which sources."""
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path

from . import VERSION

FIELDS = ("template", "number", "revision", "date", "status")


def fingerprint(source, doc, brand):
    """One value for all that makes the PDF: the Markdown file, its figures and the brand. It changes when they change."""
    source = Path(source)
    h = hashlib.sha256()
    h.update(source.read_bytes())
    for kind, _, data in doc.blocks:
        file = source.parent / data[1] if kind == "fig" else None
        if file is not None and file.is_file():
            h.update(file.read_bytes())
    for key in sorted(brand):
        value = brand[key]
        h.update(key.encode())
        h.update(value.read_bytes() if isinstance(value, Path) and value.is_file() else str(value).encode())
    return h.hexdigest()[:32]


def _text(value):
    return "<FEFF" + str(value).encode("utf-16-be").hex().upper() + ">"


def stamp(pdf, doc, brand, kind, mark):
    """Add the metadata at the end of the PDF, as the PDF format allows: the file before it does not change."""
    pdf = Path(pdf)
    data = pdf.read_bytes()
    try:
        size = int(re.findall(rb"/Size (\d+)", data)[-1])
        root = re.findall(rb"/Root (\d+ \d+ R)", data)[-1].decode()
        prev = int(re.findall(rb"startxref\s+(\d+)", data)[-1])
    except (IndexError, ValueError):
        return False
    meta = doc.meta
    now = datetime.now(timezone.utc).strftime("D:%Y%m%d%H%M%SZ")
    info = {"Title": meta.get("title", ""), "Subject": meta.get("subtitle") or kind,
            "Author": meta.get("author") or brand.get("name", ""),
            "Keywords": ", ".join(x for x in [kind] + [meta.get(k, "") for k in ("number", "revision", "status")] if x),
            "Creator": f"tech-docs {VERSION}"}
    body = "".join(f"/{k} {_text(v)}\n" for k, v in info.items() if v)
    body += f"/Producer {_text('tech-docs ' + VERSION + ', with the PDF printer of the browser')}\n"
    body += f"/CreationDate ({now})\n/ModDate ({now})\n"
    body += "".join(f"/TD{k.capitalize()} {_text(meta[k])}\n" for k in FIELDS if meta.get(k))
    body += f"/TDVersion ({VERSION})\n/TDSource ({mark})\n"
    if not data.endswith(b"\n"):
        data += b"\n"
    start = len(data)
    obj = f"{size} 0 obj\n<<{body}>>\nendobj\n".encode("ascii")
    xref = len(data) + len(obj)
    tail = (f"xref\n{size} 1\n{start:010d} 00000 n \ntrailer\n<</Size {size + 1}\n/Root {root}\n/Info {size} 0 R\n"
            f"/Prev {prev}>>\nstartxref\n{xref}\n%%EOF\n").encode("ascii")
    pdf.write_bytes(data + obj + tail)
    return True


def read(pdf):
    """The metadata that this tool wrote in a PDF: {"source": ..., "version": ...}. Empty for another PDF."""
    try:
        data = Path(pdf).read_bytes()
    except OSError:
        return {}
    out = {}
    for key, name in (("source", rb"TDSource"), ("version", rb"TDVersion")):
        found = re.findall(rb"/" + name + rb" \(([^)]*)\)", data)
        if found:
            out[key] = found[-1].decode("ascii", "replace")
    return out
