#!/usr/bin/env python3
"""Convert a religious text (EPUB, PDF, DOCX, HTML, TXT or MD) to clean UTF-8
plain text, so it is lighter to store and easy to search with find_passages.py.

    python tools/convert_text.py <input file> [output.txt]

Writes <input name>.txt beside the input when no output is given, and prints a
one-line summary. The wording is kept; only file formatting is removed. PDFs
must contain selectable text: scanned page images cannot be converted here.
Uses only the Python standard library for EPUB, DOCX and HTML. For PDF it uses
pypdf, pdfplumber or the pdftotext program, whichever is available.
"""
import html
import logging
import posixpath
import re
import shutil
import subprocess
import sys
import zipfile
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
         "blockquote", "section", "article", "dd", "dt", "pre", "hr", "td", "th"}
SKIP = {"script", "style", "head", "title"}


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif tag in BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def html_to_text(markup):
    parser = _Text()
    parser.feed(markup)
    return "".join(parser.out)


def tidy(text):
    text = html.unescape(text).replace("\r\n", "\n").replace("\r", "\n").replace(" ", " ")
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.split("\n")]
    text = "\n".join(lines)
    return re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"


def from_epub(path):
    with zipfile.ZipFile(path) as z:
        container = ElementTree.fromstring(z.read("META-INF/container.xml"))
        opf_path = next(e.get("full-path") for e in container.iter() if e.tag.endswith("rootfile"))
        opf = ElementTree.fromstring(z.read(opf_path))
        base = posixpath.dirname(opf_path)
        items = {e.get("id"): e.get("href") for e in opf.iter() if e.tag.endswith("item")}
        order = [e.get("idref") for e in opf.iter() if e.tag.endswith("itemref")]
        parts = []
        for idref in order:
            href = items.get(idref)
            if not href:
                continue
            name = posixpath.normpath(posixpath.join(base, href.split("#")[0]))
            parts.append(html_to_text(z.read(name).decode("utf-8", errors="replace")))
    return "\n\n".join(parts)


def from_docx(path):
    with zipfile.ZipFile(path) as z:
        root = ElementTree.fromstring(z.read("word/document.xml"))
    paras = []
    for p in root.iter():
        if p.tag.endswith("}p"):
            paras.append("".join(t.text or "" for t in p.iter() if t.tag.endswith("}t")))
    return "\n".join(paras)


def from_pdf(path):
    logging.getLogger("pypdf").setLevel(logging.ERROR)  # quiet font-encoding warnings
    try:
        from pypdf import PdfReader
        return "\n\n".join(page.extract_text() or "" for page in PdfReader(str(path)).pages)
    except ImportError:
        pass
    try:
        import pdfplumber
        with pdfplumber.open(str(path)) as pdf:
            return "\n\n".join(page.extract_text() or "" for page in pdf.pages)
    except ImportError:
        pass
    if shutil.which("pdftotext"):
        return subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True,
                              text=True, check=True).stdout
    sys.exit("No PDF reader available here (pypdf, pdfplumber or pdftotext). "
             "Ask the person to convert the file to plain text, for example with the free Calibre app.")


def convert(path):
    ext = path.suffix.lower()
    if ext == ".epub":
        return from_epub(path)
    if ext == ".pdf":
        return from_pdf(path)
    if ext == ".docx":
        return from_docx(path)
    if ext in (".htm", ".html", ".xhtml"):
        return html_to_text(path.read_text(encoding="utf-8", errors="replace"))
    if ext in (".txt", ".md", ".text"):
        return path.read_text(encoding="utf-8", errors="replace")
    sys.exit(f"Unsupported file type {ext}. Supported: EPUB, PDF, DOCX, HTML, TXT, MD.")


def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = Path(sys.argv[1])
    dest = Path(sys.argv[2]) if len(sys.argv) == 3 else src.with_suffix(".txt")
    if dest.resolve() == src.resolve():
        dest = src.with_name(src.stem + ".converted.txt")
    text = tidy(convert(src))
    words = len(text.split())
    if words < 50 and src.suffix.lower() == ".pdf":
        sys.exit("Almost no text found: this PDF is probably scanned page images. "
                 "It needs OCR (text recognition) before it can be used.")
    dest.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {dest} ({words:,} words, {dest.stat().st_size:,} bytes; was {src.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
