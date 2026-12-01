"""Adjust the Gemini Skills package for Gemini's limits: no code files, and a cap on total skill text.

Gemini Skills refused Maya with the complete World English Bible (about
4.3 MB of text), even split into one file per book, but installed it with the
New Testament, Psalms and Proverbs (about 2 MB in total). That is the same
selection as the Gem kit. Verses are kept whole and unchanged; the package's
manifest and sources README say which books are included and where to check
the others. Claude, ChatGPT and the other downloads keep the complete Bible.
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BIBLE = "sources/christian/world-english-bible/engwebp_vpl.txt"
CHRISTIAN_README = "sources/christian/README.md"

_spec = importlib.util.spec_from_file_location("build_gemini_kit", ROOT / "scripts" / "build_gemini_kit.py")
_kit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_kit)
BOOKS = set(_kit.NT_BOOKS) | {"PSA", "PRO"}

NOTE = (
    "\n## Gemini Skills edition\n\n"
    "In this Gemini download, `world-english-bible/engwebp_vpl.txt` holds only the New Testament, "
    "Psalms and Proverbs (whole verses, unchanged), because Gemini Skills limit the total text a skill "
    "can carry and the complete Bible exceeds it. For any other book, check the exact wording against "
    "the World English Bible at https://ebible.org/web/ before quoting; if you cannot check it, say so "
    "and offer a clearly labelled paraphrase. The Claude, ChatGPT and other downloads include the "
    "complete Bible.\n"
)


def transform(files):
    # Gemini Chat installs a skill containing scripts but refuses to load it, so the
    # Gemini package leaves tools/ out. SKILL.md already uses the tools only where
    # code can run and the tools folder is present.
    for rel in [r for r in files if r.startswith("tools/")]:
        del files[rel]
    lines = files[BIBLE].decode("utf-8").splitlines(keepends=True)
    kept = [l for l in lines if l.split(" ", 1)[0] in BOOKS]
    assert kept and all(l in lines for l in kept)
    files[BIBLE] = "".join(kept).encode("utf-8")
    manifest = json.loads(files["manifest.json"])
    for entry in manifest["files"]:
        if entry["path"] == BIBLE:
            entry["purpose"] = ("World English Bible (public domain): New Testament, Psalms and Proverbs only "
                                "in the Gemini edition; check other books at https://ebible.org/web/")
    manifest["files"] = [e for e in manifest["files"] if not e["path"].startswith("tools/")]
    files["manifest.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    files[CHRISTIAN_README] = files[CHRISTIAN_README] + NOTE.encode("utf-8")
    return files
