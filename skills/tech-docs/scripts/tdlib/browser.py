"""Find a browser on this machine and let it print a page to a PDF file."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

NAMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "microsoft-edge",
         "microsoft-edge-stable", "msedge", "brave-browser")


def find():
    """The path of Chrome, Chromium or Edge, or None."""
    given = os.environ.get("TD_BROWSER")
    if given:
        return given if Path(given).is_file() or shutil.which(given) else None
    for name in NAMES:
        path = shutil.which(name)
        if path:
            return path
    places = []
    if sys.platform == "darwin":
        for root in ("/Applications", str(Path.home() / "Applications")):
            places += [f"{root}/Google Chrome.app/Contents/MacOS/Google Chrome",
                       f"{root}/Chromium.app/Contents/MacOS/Chromium",
                       f"{root}/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                       f"{root}/Brave Browser.app/Contents/MacOS/Brave Browser"]
    elif os.name == "nt":
        for var in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
            root = os.environ.get(var)
            if root:
                places += [rf"{root}\Google\Chrome\Application\chrome.exe",
                           rf"{root}\Microsoft\Edge\Application\msedge.exe",
                           rf"{root}\Chromium\Application\chrome.exe"]
    else:
        places += ["/snap/bin/chromium", "/opt/google/chrome/chrome", "/opt/pw-browsers/chromium"]
    caches = [Path.home() / ".cache" / "ms-playwright", Path.home() / "Library" / "Caches" / "ms-playwright",
              Path("/opt/pw-browsers")]
    for cache in caches:
        if cache.is_dir():
            for sub in ("chrome-linux/chrome", "chrome-linux64/chrome", "chrome-mac/Chromium.app/Contents/MacOS/Chromium",
                        "chrome-win/chrome.exe"):
                places += [str(p) for p in sorted(cache.glob(f"chromium-*/{sub}"), reverse=True)]
    for place in places:
        if Path(place).is_file():
            return place
    return None


def print_pdf(browser, page, pdf):
    """Print the HTML file `page` to the file `pdf`. Returns an error text, or None."""
    base = [browser, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline", "--hide-scrollbars",
            "--allow-file-access-from-files", "--virtual-time-budget=10000", f"--print-to-pdf={pdf}"]
    root = sys.platform.startswith("linux") and hasattr(os, "geteuid") and os.geteuid() == 0
    # On Linux, some systems do not let the browser start its sandbox: try again without it.
    tries = [["--no-sandbox"]] if root else ([[], ["--no-sandbox"]] if sys.platform.startswith("linux") else [[]])
    message = "no message"
    for extra in tries:
        try:
            out = subprocess.run(base + extra + [Path(page).resolve().as_uri()], capture_output=True, text=True, timeout=120)
        except (OSError, subprocess.TimeoutExpired) as e:
            message = str(e)
            continue
        if Path(pdf).is_file() and Path(pdf).stat().st_size > 0:
            return None
        message = (out.stderr.strip().splitlines() or ["no message"])[-1]
    return "the browser wrote no PDF: " + message


def pages(pdf):
    """The page of each title of a PDF that this tool made: {"s1": 2, "s1_1": 3}. Empty when it cannot be read."""
    import re
    try:
        data = Path(pdf).read_bytes()
        nodes = {int(m.group(1)): [int(k) for k in re.findall(rb"(\d+) 0 R", m.group(2))]
                 for m in re.finditer(rb"(\d+) 0 obj\s*<<[^>]*?/Type /Pages[^>]*?/Kids \[([^\]]*)\]", data)}
        root = int(re.search(rb"/Type /Catalog[^>]*?/Pages (\d+) 0 R", data).group(1))
        order = []

        def walk(n):
            for kid in nodes[n]:
                walk(kid) if kid in nodes else order.append(kid)

        walk(root)
        return {m.group(1).decode(): order.index(int(m.group(2))) + 1
                for m in re.finditer(rb"/(s\d+(?:_\d+)?) \[(\d+) 0 R", data) if int(m.group(2)) in order}
    except (OSError, AttributeError, KeyError, ValueError, RecursionError):
        return {}
