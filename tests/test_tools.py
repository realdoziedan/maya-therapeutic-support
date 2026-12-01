#!/usr/bin/env python3
"""Checks for tools/find_passages.py and tools/convert_text.py.

Run from anywhere:  python tests/test_tools.py
"""
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIND, CONVERT = ROOT / "tools" / "find_passages.py", ROOT / "tools" / "convert_text.py"
BIBLE = ROOT / "sources/christian/world-english-bible/engwebp_vpl.txt"
QURAN = ROOT / "sources/islam/clearquran-allah-edition/clearquran-allah-edition.txt"
SOURCES = ROOT / "sources"


def run(*args, ok=True):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)
    assert (r.returncode == 0) == ok, f"{args}: exit {r.returncode}\n{r.stdout}\n{r.stderr}"
    return r.stdout


def check(name, out, *expect):
    for e in expect:
        assert e in out, f"{name}: expected {e!r} in:\n{out[:800]}"
    print(f"ok  {name}")


# References: single file, folder (mixed Bible, Qur'an and Markdown files), aliases, ranges, chapters
for where in (BIBLE, SOURCES):
    check(f"John 3:16-17 in {where.name}", run(FIND, where, "--ref", "John 3:16-17"),
          "John 3:16 [", "John 3:17 [", "-- 2 passage(s) found")
    check(f"Surah 2:255 in {where.name if where == SOURCES else QURAN.name}",
          run(FIND, SOURCES if where == SOURCES else QURAN, "--ref", "Surah 2:255"), "Qur'an 2:255 [", "-- 1 passage(s) found")
check("alias JHN", run(FIND, BIBLE, "--ref", "JHN 3:16"), "John 3:16 [")
check("Psalm 23 chapter", run(FIND, SOURCES, "--ref", "Psalm 23"), "Psalms 23:1 [", "-- 6 passage(s) found")
check("1 Cor 13:4", run(FIND, SOURCES, "--ref", "1 Cor 13:4"), "1 Corinthians 13:4 [", "-- 1 passage(s) found")
check("unknown book", run(FIND, BIBLE, "--ref", "Hezekiah 1:1", ok=False), "")

# Keywords: all, any, word forms, folder, max
check("all words", run(FIND, BIBLE, "--words", "forgive", "brother"), "Matthew 18:21 [", "-- 5 passage(s) found")
check("word forms", run(FIND, QURAN, "--words", "forgiv", "--max", "1"), "Qur'an ", "showing the first 1")
check("any words across folder", run(FIND, SOURCES, "--any", "anxious", "--max", "50"), "passage(s) found")

# Conversion: EPUB and DOCX, then search the converted text
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    with zipfile.ZipFile(d / "a.epub", "w") as z:
        z.writestr("mimetype", "application/epub+zip")
        z.writestr("META-INF/container.xml", '<container xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="OEBPS/c.opf"/></rootfiles></container>')
        z.writestr("OEBPS/c.opf", '<package xmlns="http://www.idpf.org/2007/opf"><manifest><item id="a" href="a.xhtml"/><item id="b" href="t/b.xhtml"/></manifest><spine><itemref idref="a"/><itemref idref="b"/></spine></package>')
        z.writestr("OEBPS/a.xhtml", "<html><head><style>p{}</style></head><body><h1>Lecture 1</h1><p>To forgive is&nbsp;to release.</p></body></html>")
        z.writestr("OEBPS/t/b.xhtml", "<html><body><p>Anger &amp; patience.</p></body></html>")
    with zipfile.ZipFile(d / "b.docx", "w") as z:
        z.writestr("word/document.xml", '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Do not </w:t></w:r><w:r><w:t>fear.</w:t></w:r></w:p></w:body></w:document>')
    run(CONVERT, d / "a.epub")
    text = (d / "a.txt").read_text()
    assert text == "Lecture 1\n\nTo forgive is to release.\n\nAnger & patience.\n", repr(text)
    print("ok  EPUB conversion")
    run(CONVERT, d / "b.docx")
    assert (d / "b.txt").read_text() == "Do not fear.\n"
    print("ok  DOCX conversion")
    check("search converted text", run(FIND, d, "--words", "forgive"), "a.txt, line 3", "-- 1 passage(s) found")

print("All tool checks passed.")
