#!/usr/bin/env python3
"""Find only the passages you need in a large religious text, instead of
reading the whole file into the conversation.

    python tools/find_passages.py <file or folder>... --words forgive anger
    python tools/find_passages.py <file>... --any worry anxious fear
    python tools/find_passages.py <file>... --ref "John 3:16-18"
    python tools/find_passages.py <file>... --ref "Surah 2:255"

--words   passages containing ALL the words (a word also matches longer forms:
          "forgiv" or "forgive" finds forgive, forgiven, forgiveness)
--any     passages containing ANY of the words
--ref     a reference: Bible "John 3:16", "JHN 3:16-18", "Psalm 23", or
          Qur'an "2:255", "Surah 2:255-257"
--max N   most passages to show (default 25); the total found is always printed

Verse-per-line files (the bundled World English Bible "GEN 1:1 ..." and
ClearQuran "2|255|...") are matched verse by verse with references. Any other
plain-text file (for example a converted personal copy) is matched paragraph by
paragraph and reported by line number. Folders are searched for .txt and .md.
Output is plain text; wording is printed exactly as stored.
"""
import argparse
import re
import sys
from pathlib import Path

BOOKS = [  # (World English Bible VPL code, name, other accepted abbreviations)
    ("GEN", "Genesis", "gen gn"), ("EXO", "Exodus", "exod ex"), ("LEV", "Leviticus", "lev lv"),
    ("NUM", "Numbers", "num nm"), ("DEU", "Deuteronomy", "deut dt"), ("JOS", "Joshua", "josh"),
    ("JDG", "Judges", "judg jdg"), ("RUT", "Ruth", "ru"), ("1SA", "1 Samuel", "1sam 1sm"),
    ("2SA", "2 Samuel", "2sam 2sm"), ("1KI", "1 Kings", "1kgs 1kg"), ("2KI", "2 Kings", "2kgs 2kg"),
    ("1CH", "1 Chronicles", "1chr"), ("2CH", "2 Chronicles", "2chr"), ("EZR", "Ezra", "ezr"),
    ("NEH", "Nehemiah", "neh"), ("EST", "Esther", "esth"), ("JOB", "Job", "jb"),
    ("PSA", "Psalms", "psalm ps psa pss"), ("PRO", "Proverbs", "prov prv pr"),
    ("ECC", "Ecclesiastes", "eccl qoh"), ("SOL", "Song of Solomon", "song sng songofsongs sos"),
    ("ISA", "Isaiah", "isa is"), ("JER", "Jeremiah", "jer"), ("LAM", "Lamentations", "lam"),
    ("EZE", "Ezekiel", "ezek ezk"), ("DAN", "Daniel", "dan dn"), ("HOS", "Hosea", "hos"),
    ("JOE", "Joel", "jl jol"), ("AMO", "Amos", "am"), ("OBA", "Obadiah", "obad ob"),
    ("JON", "Jonah", "jnh"), ("MIC", "Micah", "mic"), ("NAH", "Nahum", "nah"),
    ("HAB", "Habakkuk", "hab"), ("ZEP", "Zephaniah", "zeph"), ("HAG", "Haggai", "hag"),
    ("ZEC", "Zechariah", "zech"), ("MAL", "Malachi", "mal"), ("MAT", "Matthew", "matt mt"),
    ("MAR", "Mark", "mrk mk mr"), ("LUK", "Luke", "lk"), ("JOH", "John", "jhn jn"),
    ("ACT", "Acts", "acts ac"), ("ROM", "Romans", "rom rm"), ("1CO", "1 Corinthians", "1cor"),
    ("2CO", "2 Corinthians", "2cor"), ("GAL", "Galatians", "gal"), ("EPH", "Ephesians", "eph"),
    ("PHI", "Philippians", "phil php"), ("COL", "Colossians", "col"),
    ("1TH", "1 Thessalonians", "1thess"), ("2TH", "2 Thessalonians", "2thess"),
    ("1TI", "1 Timothy", "1tim"), ("2TI", "2 Timothy", "2tim"), ("TIT", "Titus", "tit"),
    ("PHM", "Philemon", "phlm"), ("HEB", "Hebrews", "heb"), ("JAM", "James", "jas jm"),
    ("1PE", "1 Peter", "1pet 1pt"), ("2PE", "2 Peter", "2pet 2pt"), ("1JO", "1 John", "1jn 1jhn"),
    ("2JO", "2 John", "2jn 2jhn"), ("3JO", "3 John", "3jn 3jhn"), ("JUD", "Jude", "jud"),
    ("REV", "Revelation", "rev rv revelations"),
]
NAME = {code: name for code, name, _ in BOOKS}
ALIAS = {}
for code, name, other in BOOKS:
    for key in [code, name, *other.split()]:
        ALIAS[re.sub(r"[^0-9a-z]", "", key.lower())] = code

BIBLE_LINE = re.compile(r"^([1-3]?[A-Z]{2,3}) (\d+):(\d+) (.*)$")
QURAN_LINE = re.compile(r"^(\d+)\|(\d+)\|(.*)$")


def files_from(paths):
    for p in map(Path, paths):
        if p.is_dir():
            yield from sorted(f for f in p.rglob("*") if f.suffix.lower() in (".txt", ".md"))
        elif p.is_file():
            yield p
        else:
            sys.exit(f"Not found: {p}")


def units(path):
    """Yield (reference or line label, text, kind) for each verse or paragraph."""
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    sample = [l for l in lines[:50] if l.strip()]
    if sample and sum(bool(BIBLE_LINE.match(l)) for l in sample) > len(sample) * 0.8:
        for l in lines:
            m = BIBLE_LINE.match(l)
            if m:
                yield (m.group(1), int(m.group(2)), int(m.group(3))), m.group(4), "bible"
        return
    if sample and sum(bool(QURAN_LINE.match(l)) for l in sample) > len(sample) * 0.8:
        for l in lines:
            m = QURAN_LINE.match(l)
            if m:
                yield (int(m.group(1)), int(m.group(2))), m.group(3), "quran"
        return
    para, start = [], None
    for n, l in enumerate(lines + [""], 1):
        if l.strip():
            if start is None:
                start = n
            para.append(l.strip())
        elif para:
            yield start, " ".join(para), "text"
            para, start = [], None


def label(ref, kind, path):
    if kind == "bible":
        return f"{NAME.get(ref[0], ref[0])} {ref[1]}:{ref[2]}"
    if kind == "quran":
        return f"Qur'an {ref[0]}:{ref[1]}"
    return f"{path.name}, line {ref}"


def parse_ref(text):
    t = text.strip()
    m = re.match(r"^(?:surah|sura|quran|qur'an)?\s*(\d{1,3}):(\d+)(?:\s*-\s*(\d+))?$", t, re.I)
    if m and not re.match(r"^[1-3]\s", t):
        first, last = int(m.group(2)), int(m.group(3) or m.group(2))
        return "quran", int(m.group(1)), (first, last)
    m = re.match(r"^([1-3]?\s*[A-Za-z][A-Za-z .]*?)\s*(\d+)(?::(\d+)(?:\s*-\s*(\d+))?)?$", t)
    if not m:
        sys.exit(f"Could not read the reference '{text}'. Try 'John 3:16', 'Psalm 23' or 'Surah 2:255'.")
    code = ALIAS.get(re.sub(r"[^0-9a-z]", "", m.group(1).lower()))
    if not code:
        sys.exit(f"Unknown book '{m.group(1).strip()}'.")
    verses = None if not m.group(3) else (int(m.group(3)), int(m.group(4) or m.group(3)))
    return "bible", (code, int(m.group(2))), verses


def word_pattern(word):
    return re.compile(r"\b" + re.escape(word.lower().rstrip("*")), re.I)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--words", nargs="+")
    group.add_argument("--any", nargs="+")
    group.add_argument("--ref")
    ap.add_argument("--max", type=int, default=25)
    a = ap.parse_args()

    if a.ref:
        kind, key, verses = parse_ref(a.ref)

        def wanted(ref, k):
            if k != kind:
                return False
            if kind == "quran":
                return ref[0] == key and verses[0] <= ref[1] <= verses[1]
            return (ref[0], ref[1]) == key and (verses is None or verses[0] <= ref[2] <= verses[1])
    else:
        terms = [word_pattern(w) for w in (a.words or a.any)]
        need_all = bool(a.words)

        def wanted(ref, k, text=None):
            hits = [bool(p.search(text)) for p in terms]
            return all(hits) if need_all else any(hits)

    found, shown = 0, []
    for path in files_from(a.paths):
        for ref, text, unit_kind in units(path):
            ok = wanted(ref, unit_kind) if a.ref else wanted(ref, unit_kind, text)
            if ok:
                found += 1
                if len(shown) < a.max:
                    shown.append(f"{label(ref, unit_kind, path)} [{path.name}]: {text}")
    for line in shown:
        print(line)
    more = f"; showing the first {len(shown)} (use --max to see more, or narrow the search)" if found > len(shown) else ""
    print(f"-- {found} passage(s) found{more}")


if __name__ == "__main__":
    main()
