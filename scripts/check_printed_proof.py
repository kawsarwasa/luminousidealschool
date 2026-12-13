"""Check that each renderer produced one page with selectable Bengali and embedded fonts."""
from pathlib import Path
import re
import subprocess
import sys


def output(*args):
    return subprocess.check_output(args, text=True, encoding="utf-8")


def verify(pdf):
    info = output("pdfinfo", str(pdf))
    if not re.search(r"^Pages:\s+1\s*$", info, re.M):
        raise ValueError(f"{pdf}: expected a one-page proof")
    fonts = output("pdffonts", str(pdf))
    if not any("Bengali" in line and re.search(r"\byes\b", line) for line in fonts.splitlines()):
        raise ValueError(f"{pdf}: embedded Bengali font missing")
    text = output("pdftotext", "-enc", "UTF-8", str(pdf), "-")
    if len(set(re.findall(r"[\u0980-\u09ff]", text))) < 12 or not all(s in text for s in ("22", "7")):
        raise ValueError(f"{pdf}: Bengali text or fraction missing in synthetic proof: {text!r}")
    print(f"{pdf.name}: one page, selectable Bengali, fraction and embedded font")


if __name__ == "__main__":
    for argument in sys.argv[1:]:
        verify(Path(argument))
