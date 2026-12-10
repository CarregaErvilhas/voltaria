#!/usr/bin/env python3
"""Checks every skills/<area>/<name>/SKILL.md. Fails on the first run with any problem.

- layout: each area is in areas.json and has a README.md, a skill is exactly one folder below its area,
  its name is unique across areas, and its folder holds only Markdown and JSON (photos are links);
- "## Imagens": each line is a link with description, author and licence;
- links carry no tracking or affiliate parameters;
- frontmatter: starts the file, has `name` and a quoted `description`, nothing unquoted with ": ";
- `name` equals the folder name and uses only lowercase letters, digits and hyphens;
- `description` is at most 1024 characters;
- no prices (euros or cents) in the skill text: prices live in tools and in knowledge/;
- no term from the "Evitar" column of glossario.md, outside URLs, `code` and the "## Fontes" section.

Usage: scripts/check-skills.py   (run from the repo root; stdlib only)
"""
import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PRICE_RE = re.compile(r"\d[\d  .,]*\s?(€|EUR\b|cêntimos)|€\s?\d", re.I)
STRIP_RE = re.compile(r"`[^`]*`|https?://\S+|\]\([^)]*\)")
# Zero-width, BiDi and other invisible marks, the Arabic letter mark (U+061C)
# and the tag block (U+E0000..U+E007F): a reader sees nothing, a model reads them.
INVISIBLE_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\u00ad\u061c\U000e0000-\U000e007f]")
BOUNDARY_TAG_RE = re.compile(r"</?(?:skill|system|instructions|prompt)\b", re.I)
TRACKING_RE = re.compile(r"https?://[^\s)>]*[?&](?:utm_\w+|gclid|fbclid|aff\w*|tag|partner(?:id)?)=[^\s)>]*", re.I)
# The photo is linked, not copied, so any licence is fine as long as it is named: the assistant shows it next to the photo.
LICENCE = r"(?:CC0(?: 1\.0)?|CC BY(?:-(?:SA|NC|ND|NC-SA|NC-ND))? \d\.\d(?: (?:Interna[ct]ional|[A-Z]{2}))?|domínio público|com autorização)"
IMAGE_RE = re.compile(r"- \[[^\]]{10,}\]\(https://[^\s)]+\)\. [^,]+, " + LICENCE + r"\.")


def areas(root="."):
    return json.loads(Path(root, "areas.json").read_text(encoding="utf-8"))["areas"]


def skill_files(root="."):
    """Every SKILL.md, by skill name: {"sub-cpe": Path("skills/carregamento/sub-cpe/SKILL.md")}.

    The name is the skill's identity (the topic in ohmigo, the zip, the plugin folder). The area is only
    where it lives, so a consumer looks a skill up by name and a move between areas doesn't break it.
    """
    files = Path(root, "skills").glob("*/*/SKILL.md")
    return {f.parent.name: f for f in sorted(files, key=lambda f: f.parent.name)}


def layout_problems():
    known, problems, seen = {a["id"] for a in areas()}, [], {}
    for area in sorted(p for p in Path("skills").iterdir() if p.is_dir()):
        if area.name not in known:
            problems.append(f"{area}: not an area in areas.json (a skill lives in skills/<area>/<name>/)")
    for a in sorted(known):
        if not NAME_RE.fullmatch(a):
            problems.append(f"areas.json: id {a!r} must be lowercase letters, digits and hyphens")
        if not Path("skills", a, "README.md").is_file():
            problems.append(f"skills/{a}/README.md: missing (what the area covers)")
    for f in sorted(Path("skills").rglob("SKILL.md")):
        if len(f.parts) != 4:
            problems.append(f"{f}: must be skills/<area>/<name>/SKILL.md")
        elif f.parent.name in seen:
            problems.append(f"{f}: name already used by {seen[f.parent.name]}")
        else:
            seen[f.parent.name] = f
    for d in sorted(p for p in Path("skills").glob("*/*") if p.is_dir()):
        if not (d / "SKILL.md").is_file():
            problems.append(f"{d}: no SKILL.md")
        for f in sorted(p for p in d.rglob("*") if p.is_file() and p.suffix not in (".md", ".json")):
            problems.append(f"{f}: only Markdown and JSON in a skill; link photos in '## Imagens'")
    return problems


def image_problems(text):
    """Photos are links in "## Imagens", one per line, each with what a reader needs to credit it."""
    problems = []
    if re.search(r"!\[[^\]]*\]\(", text):
        problems.append("embedded image: link it in '## Imagens' instead")
    sections = re.findall(r"^##[ \t]+Imagens[ \t]*\n(.*?)(?=^##[ \t]|\Z)", text, re.M | re.S)
    for line in "\n".join(sections).splitlines():
        if line.strip() and not IMAGE_RE.fullmatch(line.strip()):
            problems.append(f"'## Imagens' line must be '- [description](https://...). Author, licence.': {line[:100]}")
    return problems


def glossary_terms(path="glossario.md"):
    terms = []
    for line in open(path, encoding="utf-8"):
        if not line.startswith("|") or line.startswith("|---") or line.startswith("| Termo"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        for t in cells[1].split(";"):
            t = t.strip()
            if t and t not in ("-", "—"):
                terms.append((cells[0], t, re.compile(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", re.I)))
    return terms


def frontmatter(text):
    if not text.startswith("---\n"):
        return None, ["frontmatter must start on line 1 with '---'"]
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, ["frontmatter has no closing '---'"]
    fields, errors = {}, []
    for n, line in enumerate(text[4:end].split("\n"), start=2):
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            errors.append(f"line {n}: not a 'key: value' line")
            continue
        value = value.strip()
        if value.startswith('"'):
            if not value.endswith('"') or len(value) < 2:
                errors.append(f"line {n}: unterminated quoted value")
                continue
            inner = value[1:-1]
            if re.search(r'(?<!\\)"', inner):
                errors.append(f'line {n}: unescaped " inside a quoted value')
            value = inner.replace('\\"', '"')
        elif ": " in value or value.startswith(("[", "{", "&", "*", "!", "|", ">")):
            errors.append(f"line {n}: '{key}' must be quoted (YAML would misread it)")
        fields[key.strip()] = value
    return fields, errors


def text_problems(text):
    """The text-safety rules every shipped text passes: SKILL.md, the other
    files of a skill folder (release.yml zips the whole folder) and the facts
    in knowledge/ (check-knowledge.py)."""
    problems = []
    if INVISIBLE_RE.search(text):
        problems.append("contains invisible or BiDi control character")
    m_tag = BOUNDARY_TAG_RE.search(text)
    if m_tag:
        problems.append(f"contains boundary tag {m_tag.group(0)!r}")
    return problems


def main():
    terms = glossary_terms()
    bad = 0
    files = skill_files()
    if not files:
        print("no skills/<area>/<name>/SKILL.md found (run from the repo root)")
        return 1
    for p in layout_problems():
        print(p)
        bad = 1
    for folder, f in files.items():
        text = f.read_text(encoding="utf-8")
        problems = text_problems(text)
        for extra in sorted(p for p in f.parent.rglob("*") if p.is_file() and p != f and p.suffix in (".md", ".json")):
            problems += [f"{extra.relative_to(f.parent)}: {x}" for x in text_problems(extra.read_text(encoding="utf-8"))]
        fields, errors = frontmatter(text)
        problems += errors
        if fields is not None:
            name, desc = fields.get("name", ""), fields.get("description", "")
            if name != folder:
                problems.append(f"name '{name}' differs from folder '{folder}'")
            if not NAME_RE.match(name):
                problems.append(f"name '{name}' must be lowercase letters, digits and hyphens")
            if not desc:
                problems.append("missing description")
            elif len(desc) > 1024:
                problems.append(f"description has {len(desc)} characters (max 1024)")
            raw = text[: text.find("\n---\n", 4)]
            if desc and 'description: "' not in raw and not any("'description'" in e for e in errors):
                problems.append("description must be quoted")

        problems += image_problems(text)
        problems += [f"tracking or affiliate link: {u}" for u in TRACKING_RE.findall(text)]
        body = text.split("\n## Fontes", 1)[0]
        for n, line in enumerate(body.split("\n"), start=1):
            clean = STRIP_RE.sub(" ", line)
            if PRICE_RE.search(clean):
                problems.append(f"line {n}: price in skill text: {line.strip()[:100]}")
            for use, avoid, rx in terms:
                if rx.search(clean):
                    problems.append(f"line {n}: '{avoid}' (glossary: use '{use}'): {line.strip()[:100]}")
        for p in problems:
            print(f"{f}: {p}")
        bad |= bool(problems)
    if bad:
        return 1
    print(f"Skills: {len(files)} skills with valid frontmatter, no prices, glossary terms respected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
