#!/usr/bin/env python3
"""Build the downloadable release files, one per AI platform, into release/assets/,
plus the release notes in release/NOTES.md. Settings live in release.json.

  python scripts/build_release.py                 build everything
  python scripts/build_release.py --print-version print the package version only

Asset names carry no version number, so the links
https://github.com/<owner>/<repo>/releases/latest/download/<asset>
always point to the newest release.
"""
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
OUT = ROOT / "release"
ASSETS = OUT / "assets"
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
GEMINI_MAX_BYTES = 2_300_000  # uncompressed; 2.0 MB and 2.23 MB packages tested in Gemini, 5.2 MB failed


def version() -> str:
    src = ROOT / CFG["version_file"]
    text = src.read_text(encoding="utf-8")
    if src.suffix == ".json":
        return json.loads(text)["version"]
    m = re.search(r'^\s*version:\s*"?([0-9]+\.[0-9]+\.[0-9]+)"?', text, re.M)
    if not m:
        sys.exit(f"No version found in {CFG['version_file']}")
    return m.group(1)


def skill_files():
    """Files that go in the skill package, as paths relative to ROOT, sorted."""
    files = []
    for entry in CFG["skill_include"]:
        p = ROOT / entry
        if p.is_file():
            files.append(p)
        elif p.is_dir():
            files += [f for f in p.rglob("*") if f.is_file() and not any(
                part.startswith(".") for part in f.relative_to(ROOT).parts)]
        else:
            sys.exit(f"release.json lists {entry}, which does not exist")
    return sorted({f.relative_to(ROOT).as_posix() for f in files})


def check_skill_md():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    assert m, "SKILL.md must start with YAML frontmatter"
    front = m.group(1)
    name = re.search(r"^name:\s*(\S+)", front, re.M)
    assert name and name.group(1) == CFG["name"], "SKILL.md name must match release.json name"
    assert re.search(r"^description:", front, re.M), "SKILL.md needs a description"
    # Claude's skill upload rejects unknown top-level keys such as `version`.
    top_keys = set(re.findall(r"^([A-Za-z_-]+):", front, re.M))
    extra = top_keys - {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
    assert not extra, f"SKILL.md frontmatter has keys Claude rejects: {sorted(extra)}"


def write_skill_zip(dest: Path, files):
    """A ZIP holding one folder named after the skill, with SKILL.md at its top.
    This is the layout Claude, ChatGPT, Claude Code and Codex all expect."""
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in files:
            info = zipfile.ZipInfo(f"{CFG['name']}/{rel}", FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (ROOT / rel).read_bytes())


def gemini_skill_md() -> bytes:
    """SKILL.md for the Gemini Skills package: frontmatter reduced to name and
    description (Gemini's importer is strict), body unchanged."""
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    front, body = m.group(1), text[m.end():]
    keep, current = [], None
    for line in front.splitlines():
        key = re.match(r"^([A-Za-z_-]+):", line)
        if key:
            current = key.group(1)
        if current in ("name", "description"):
            keep.append(line)
    return ("---\n" + "\n".join(keep) + "\n---\n" + body).encode("utf-8")


def write_gemini_skill_zip(dest: Path, files):
    """A Gemini Skills upload: the skill's files at the archive root (no
    wrapper folder), with the real references/, docs/ and templates/ paths
    that SKILL.md cites."""
    contents = {rel: gemini_skill_md() if rel == "SKILL.md" else (ROOT / rel).read_bytes() for rel in files}
    if CFG.get("gemini_transform"):  # optional per-repo adjustment, e.g. to fit Gemini's size limit
        spec = importlib.util.spec_from_file_location("gemini_transform", ROOT / CFG["gemini_transform"])
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        contents = module.transform(contents)
    # Gemini refused an HTML file in a skill, and refused a skill carrying about 5 MB
    # of text while one of about 2 MB installed.
    assert not [r for r in contents if r.lower().endswith((".htm", ".html"))], "Gemini Skills reject HTML files"
    code = [r for r in contents if r.lower().endswith((".py", ".sh", ".js", ".ts", ".rb", ".pl", ".ps1", ".bat"))]
    assert not code, f"Gemini Chat will not load a skill containing code: {code}"
    total = sum(map(len, contents.values()))
    assert total <= GEMINI_MAX_BYTES, f"Gemini package is {total:,} bytes; keep it under {GEMINI_MAX_BYTES:,} (5.2 MB failed to install)"
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for rel, data in sorted(contents.items()):
            info = zipfile.ZipInfo(rel, FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)


def changelog_section(heading_prefix: str) -> str:
    text = (ROOT / CFG["changelog"]).read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(heading_prefix)}\b.*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def notes(v: str, names) -> str:
    base = f"https://github.com/{CFG['repo']}/releases/download/v{v}"
    rows = "\n".join(f"| {label} | [{names[key]}]({base}/{names[key]}) |" for key, label in [
        ("skill", "**Claude** (claude.ai, desktop and mobile apps)"),
        ("claude_zip", "Claude, if your app won't take the .skill file"),
        ("chatgpt", "**ChatGPT**"),
        ("gemini_skill", "**Gemini** (Skills)"),
        ("gemini", "Gemini, if your account still uses Gems"),
        ("any_ai", "**Any other AI**, or to load it into a single chat"),
        ("guide", "Step-by-step guide for every platform"),
    ])
    parts = [
        f"## Download {CFG['title']} {v}",
        "Pick the file for the AI you use. Step-by-step instructions for each one are in "
        f"[START-HERE.md]({base}/{names['guide']}) and in the repository's "
        f"[INSTALL.md](https://github.com/{CFG['repo']}/blob/v{v}/INSTALL.md).",
        "| I use… | Download this |\n|---|---|\n" + rows,
        "**Claude Code or Codex:** no download needed. Run:\n\n```sh\n"
        f"npx skills add {CFG['repo']} --skill {CFG['name']} -g -a claude-code -a codex -y\n```",
        "**No install at all:** paste this into an AI chat that can open web links:\n\n> "
        + CFG["live_prompt"].replace("{RAW_URL}", raw_single_url()),
        f"> {CFG['disclaimer']}",
    ]
    changes = changelog_section(v)
    if changes:
        parts.append(f"## What's in {v}\n\n{changes}")
    unreleased = changelog_section("Unreleased")
    if unreleased:
        parts.append(f"## Also in this release\n\n{unreleased}")
    return "\n\n".join(parts) + "\n"


def raw_single_url() -> str:
    return f"https://raw.githubusercontent.com/{CFG['repo']}/main/{CFG['single_file']}"


def main():
    v = version()
    if "--print-version" in sys.argv:
        print(v)
        return
    check_skill_md()
    for script in ("build_single_file.py", "build_gemini_kit.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)

    shutil.rmtree(OUT, ignore_errors=True)
    ASSETS.mkdir(parents=True)
    n = CFG["name"]
    names = {
        "skill": f"{n}-claude.skill",
        "claude_zip": f"{n}-claude.zip",
        "chatgpt": f"{n}-chatgpt.zip",
        "gemini_skill": f"{n}-gemini.zip",
        "gemini": f"{n}-gemini-gem.zip",
        "gemini_txt": f"{n}-gemini-gem-INSTRUCTIONS.txt",
        "any_ai": f"{n}-any-ai.md",
        "guide": "START-HERE.md",
    }
    files = skill_files()
    assert "SKILL.md" in files
    for key in ("skill", "claude_zip", "chatgpt"):
        write_skill_zip(ASSETS / names[key], files)
    write_gemini_skill_zip(ASSETS / names["gemini_skill"], files)
    gem = ROOT / CFG["gemini_kit"]
    shutil.copyfile(gem.with_suffix(".zip"), ASSETS / names["gemini"])
    shutil.copyfile(gem.parent / f"{gem.name}-INSTRUCTIONS.txt", ASSETS / names["gemini_txt"])
    shutil.copyfile(ROOT / CFG["single_file"], ASSETS / names["any_ai"])
    shutil.copyfile(ROOT / "INSTALL.md", ASSETS / names["guide"])
    (OUT / "NOTES.md").write_text(notes(v, names), encoding="utf-8", newline="\n")

    # Sanity checks on what we are about to publish.
    with zipfile.ZipFile(ASSETS / names["skill"]) as z:
        listed = z.namelist()
        assert f"{n}/SKILL.md" in listed and len(listed) == len(files)
        assert z.read(f"{n}/SKILL.md") == (ROOT / "SKILL.md").read_bytes()
    with zipfile.ZipFile(ASSETS / names["gemini_skill"]) as z:
        listed = z.namelist()
        assert "SKILL.md" in listed and set(listed) <= set(files)  # a transform may leave files out
        head = z.read("SKILL.md").decode("utf-8").split("\n---\n", 1)[0]
        assert re.findall(r"^([A-Za-z_-]+):", head, re.M) == ["name", "description"], head
        for target in re.findall(r"`((?:references|docs|templates)/[^`]+\.md)`", (ROOT / "SKILL.md").read_text()):
            assert target in listed, f"SKILL.md cites {target}, missing from the Gemini package"
    print(f"{CFG['title']} {v}: {len(files)} files in the skill package")
    for p in sorted(ASSETS.iterdir()):
        print(f"  {p.name:55} {p.stat().st_size:>10,} bytes")
    print("  release/NOTES.md (release description)")


if __name__ == "__main__":
    main()
