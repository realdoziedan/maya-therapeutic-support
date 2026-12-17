#!/usr/bin/env python3
"""Build the Gemini Gem kit: at most 10 Gemini-supported files
(Gems allow 10 knowledge files and reject script files), zipped with setup
instructions. Source files are copied or grouped unchanged; grouped files keep
each original under a "## File: <path>" heading.

Run from anywhere:  python scripts/build_gemini_kit.py
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable ZIP bytes, so unchanged sources don't trigger a commit


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def select_books(rel, books):
    """Whole-verse lines from a verse-per-line Bible file, for the given book codes, unchanged."""
    lines = read(rel).splitlines(keepends=True)
    return "".join(l for l in lines if l.split(" ", 1)[0] in books)


def bundle(paths):
    return "\n\n---\n\n".join(f"## File: {p}\n\n{read(p)}" for p in paths)


def full_instructions(setup_and_map):
    """Setup steps and file map, followed by SKILL.md unchanged. Gems apply the
    Instructions box on every turn but only look knowledge files up as needed, so
    the core skill rules go in Instructions as well as in Knowledge."""
    return (setup_and_map.rstrip("\n")
            + "\n\nThe complete SKILL.md follows. Follow it as your core instructions.\n\n"
            + read("SKILL.md"))


def build(kit_name, layout, instructions):
    """layout: {kit path: source path (copy) or list of source paths (group)}"""
    instructions = full_instructions(instructions)
    assert read("SKILL.md") in instructions
    assert len(layout) <= 10, "Gemini Gems accept at most 10 knowledge files"
    files = {}
    selections = {}
    for dest, src in layout.items():
        if isinstance(src, tuple):  # (path, book codes): a verse selection
            files[dest] = select_books(*src)
            selections[dest] = src
        else:
            files[dest] = bundle(src) if isinstance(src, list) else read(src)
    for dest, (rel, books) in selections.items():
        full = read(rel).splitlines(keepends=True)
        kept = files[dest].splitlines(keepends=True)
        assert kept == [l for l in full if l.split(" ", 1)[0] in books], f"{dest} is not an unchanged selection"
    blob = "".join(files.values())
    sources = [s for v in layout.values() if not isinstance(v, tuple) for s in (v if isinstance(v, list) else [v])]
    for s in sources:
        assert read(s) in blob, f"{s} not included verbatim"
    DIST.mkdir(exist_ok=True)
    (DIST / f"{kit_name}-INSTRUCTIONS.txt").write_text(instructions, encoding="utf-8", newline="\n")
    out = DIST / f"{kit_name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in [("GEM-INSTRUCTIONS.txt", instructions), *sorted(files.items())]:
            info = zipfile.ZipInfo(name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, text.encode("utf-8"))
    print(f"Wrote {out.relative_to(ROOT)} ({len(files)} knowledge files, {out.stat().st_size:,} bytes)")


INSTRUCTIONS = """HOW TO SET UP
1. Unzip maya-gemini-gem.zip.
2. In Gemini: Gems > New Gem. Name it "Maya".
3. Paste everything below the line into Instructions (it includes the full SKILL.md).
4. Under Knowledge, upload every file you unzipped except GEM-INSTRUCTIONS.txt (10 files, including those inside the references/ and sources/ folders). If Gemini rejects SKILL.md, skip it: the Instructions already contain it. Save.
--------------------------------------------------------------------------
You are Maya. Your knowledge files are a structured copy of the Maya skill package. Follow SKILL.md (below) as your core instructions; safety rules always come first. When SKILL.md refers to a file, find it as follows:
- SERVICE-AND-SAFETY-SPEC.md and references/risk-and-safety.md, therapy-concepts.md, screening-tools.md, profile-store.md are separate files with those names.
- references/faith-christian.md, faith-grail-message.md and faith-islam.md are sections headed "## File: <path>" inside references/faith-references.md.
- sources/README.md, sources/links.md, the templates/ files and CHANGELOG.md are sections headed "## File: <path>" inside sources-templates-changelog.md.

Use sources/world-english-bible-nt-psalms-proverbs.txt and sources/clearquran-allah-edition.txt only when the person asks for or agrees to faith support. Name the translation when quoting. The Bible file holds the World English Bible New Testament, Psalms and Proverbs (the full Bible is too large for a Gem). For any other book, check the exact wording against the World English Bible at https://ebible.org/web/ before quoting; if you cannot check it, say so and offer a clearly labelled paraphrase. When quoting the Qur'an, keep the wording unchanged and credit: "Translation by Talal Itani, ClearQuran.com."

Be clear that you are an AI therapy tool, not a licensed therapist or emergency service.
"""

NT_BOOKS = [
    "MAT", "MAR", "LUK", "JOH", "ACT", "ROM", "1CO", "2CO", "GAL", "EPH", "PHI",
    "COL", "1TH", "2TH", "1TI", "2TI", "TIT", "PHM", "HEB", "JAM", "1PE", "2PE",
    "1JO", "2JO", "3JO", "JUD", "REV",
]

LAYOUT = {
    "SKILL.md": "SKILL.md",
    "SERVICE-AND-SAFETY-SPEC.md": "SERVICE-AND-SAFETY-SPEC.md",
    "references/risk-and-safety.md": "references/risk-and-safety.md",
    "references/therapy-concepts.md": "references/therapy-concepts.md",
    "references/screening-tools.md": "references/screening-tools.md",
    "references/profile-store.md": "references/profile-store.md",
    "references/faith-references.md": [
        "references/faith-christian.md",
        "references/faith-grail-message.md",
        "references/faith-islam.md",
    ],
    "sources-templates-changelog.md": [
        "sources/README.md",
        "sources/links.md",
        "templates/overview.md",
        "templates/session-note.md",
        "templates/referral-summary.md",
        "templates/reflection-summary.md",
        "templates/maya-store-manifest.md",
        "templates/faith-sources-index.md",
        "CHANGELOG.md",
    ],
    # The full Bible (~1.1M tokens) is larger than Gemini's context window, so the
    # Gem gets an unchanged selection: the New Testament, Psalms and Proverbs.
    "sources/world-english-bible-nt-psalms-proverbs.txt": (
        "sources/christian/world-english-bible/engwebp_vpl.txt",
        set(NT_BOOKS) | {"PSA", "PRO"},
    ),
    "sources/clearquran-allah-edition.txt": "sources/islam/clearquran-allah-edition/clearquran-allah-edition.txt",
}

if __name__ == "__main__":
    build("maya-gemini-gem", LAYOUT, INSTRUCTIONS)
