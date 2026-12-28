#!/usr/bin/env python3
"""Builds the Claude plugin folder from the repo, for the `plugin` branch that the directory follows.

The repo root can't be the plugin: the directory scans the whole plugin folder, and site/, scripts/
and evals/ (images the scripts render, an API key read from the environment) hold every version for
a reviewer. So the plugin is only what Claude reads:

- .claude-plugin/plugin.json: plugin/plugin.json with `version` set;
- .claude-plugin/icon.png: the Voltaria icon (the directory takes it only on the first submission);
- skills/<name>/, without the area folders of the repo: Claude finds a plugin's skills one level down;
- knowledge/*.json, glossario.md (the skills point to it), LICENSE;
- README.md: plugin/README.md, which says what the plugin sends where (the security scan reads it).

The directory's policy refuses web addresses, emails and bare domains in a plugin's text, outside
README.md and the link fields of plugin.json. So the skills, glossario.md and knowledge/ go in
without them: a Markdown link keeps its text, a bare address goes, and the `url` fields of the facts
go, keeping the source's name. The repo keeps the links; ohmigo serves the skills with them.

It also refuses an update whose text has code blocks or anything shaped like an address (2.1.5 and
2.2.1): the formulas in a code block become a list, section 5.1.2.1.1 of a guide, which reads as an
IP address, becomes "5.1.2, ponto 1.1", and MOBI.DATA becomes "MOBI DATA".

Fails if the result holds anything the directory would hold for review: a file type other than
text, PNG, JSON or Markdown, a non-image file over 256 KiB, or text the policy refuses (FORBIDDEN).

Usage: scripts/build-plugin.py VERSION OUT_DIR   (run from the repo root; stdlib only)
       VERSION is MAJOR.MINOR.PATCH, the release tag without the "v".
"""
import importlib.util
import json
import os
import re
import shutil
import sys

MAX_TEXT = 256 * 1024
TEXT = (".md", ".json")
# Files the directory lets keep web addresses.
EXEMPT = {"README.md", "LICENSE", os.path.join(".claude-plugin", "plugin.json")}
# plugin.json may hold addresses in its link fields only. author.email stays: the directory's scan
# of 2.0.0 listed the files it refused, and plugin.json, which has it, wasn't one of them.
MANIFEST_LINKS = {"url", "homepage", "repository", "privacyPolicyUrl", "email"}

# A host is lower-case labels joined by dots, ending in a country code or a common generic top-level
# domain. The first label has two characters or more, so "n.os" (números) and "art.º" stay; upper
# case is left alone, as in E-REDES's document code "NTS.PT.GC.0009"; and so are file names
# (SKILL.md: "md" is a country code) and dotted field names such as `support.phone`.
FILE_EXT = r"(?:md|json|txt|csv|xml|pdf|png|jpe?g|svg|html?|ya?ml|zip|py|sh|js|mjs)"
TLD = r"(?:(?!" + FILE_EXT + r"\b)[a-z]{2}|com|net|org|edu|gov|int|mil|info|biz|app|dev|online|site)"
HOST = r"(?<![\w.@-])(?:www\.)?([a-z0-9][a-z0-9-]+)(?:\.[a-z0-9-]+)*\." + TLD + r"\b(?![\w-])"
# The target may hold one level of balanced parentheses, as in .../a(b)c.
# An optional "title" may follow the target.
MD_LINK = re.compile(r"\[([^\]\n]*)\]\((?:[^()\s]|\([^()\s]*\))*(?:\s+\"[^\"\n]*\")?\)")
CODE_URL = re.compile(r"`[^`\n]*https?://[^`\n]*`", re.I)
AUTOLINK = re.compile(r"<https?://[^>\s]+>", re.I)
URL = re.compile(r"https?://[^\s<>`]+", re.I)
# Files of the repo that the plugin doesn't ship, such as `docs/fontes/dgeg.md`: the directory's scan
# took "dgeg.md" for an address (.md is a country code), and Claude can't open them anyway.
REPO_PATH = re.compile(r"\s*`docs/[^`\s]+`")
# "e o email x@y", "email x@y" or "x@y": the words that introduce it go with it.
# "Dúvidas: x@y." as a whole sentence goes whole.
EMAIL_SENTENCE = re.compile(r"\s*[A-ZÀ-Ý][\wÀ-ÿ-]*:\s*[\w.+-]+@[\w-]+(?:\.[\w-]+)+\.")
EMAIL = re.compile(r"(?:,?\s+e\s+)?(?:\bo\s+)?(?:\be-?mail\s+)?[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
DOMAIN_IN_PARENS = re.compile(r"\s*\(" + HOST + r"\)")
# A bare host keeps its first name: "e-clearing.net" is e-clearing, "www.dgeg.gov.pt" is dgeg.
DOMAIN = re.compile(HOST)

# "```a × b```" on one line is code inside the text, not a fence.
FENCE = re.compile(r"^\s*(?:(`{3,})[^`]*|(~{3,}).*)$")
# A fence inside a quote or a list item isn't turned into a list: the build refuses it.
NESTED_FENCE = re.compile(r"^\s*(?:(?:>|[-*+]|\d+[.)])\s*)*(?:`{3,}[^`]*|~{3,}.*)$")
# Section numbers of the DGEG guide and of the RTIEBT with four levels or more.
SECTION = re.compile(r"(?<![\w.])(\d+\.\d+\.\d+)\.(\d+(?:\.\d+)*)(?![\w])")
# Names of two upper-case words, such as MOBI.DATA. "MOBI.E" and "NTS.PT.GC.0009" stay: they passed.
CAPS_NAME = re.compile(r"(?<![\w.])([A-Z]{2,})\.([A-Z]{2,})(?!\w|\.\w)")

# What the directory's check refuses, as far as its findings say.
FORBIDDEN = [
    (re.compile(r"https?://|\bwww\.", re.I), "web address"),
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "email address"),
    (DOMAIN, "bare domain"),
    (re.compile(r"\]\("), "link"),
    (NESTED_FENCE, "code block"),
    (re.compile(r"\d+(?:\.\d+){3}"), "number like an IP address"),
    (CAPS_NAME, "name like an address"),
    (re.compile(r"\bdocs/"), "repo path"),
    (re.compile(r"\w@\w"), "email-like name"),
    # Dotted names such as `window.top` read as addresses; shipped file names (glossario.md) don't.
    (re.compile(r"`[A-Za-z_]\w*(?:\.\w+)*\.(?!md`|json`)\w+`"), "dotted name"),
    (re.compile(r"&#\d+;|&#x[0-9a-f]+;", re.I), "character code"),
    (re.compile(r"\$\{|\$[A-Z][A-Z0-9_]{2,}"), "variable"),
    (re.compile(r"\b(?:npm|npx|pipx?|uvx|brew|curl|wget)\b"), "command"),
    (re.compile(r"\.mcp\.json|\bCLAUDE\.md|\bAGENTS\.md|--allowedTools|\bSessionStart\b|\bPreToolUse\b"),
     "agent setting"),
]


def skill_files():
    """skill_files() from check-skills.py (one source for where the skills are)."""
    spec = importlib.util.spec_from_file_location("check_skills", os.path.join("scripts", "check-skills.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.skill_files()


GONE = "\0"  # where an address was, until _tidy has used it


def _drop_url(match):
    """A bare address goes; the punctuation that ends the sentence stays."""
    url = match.group(0)
    tail = ""
    while url and (url[-1] in ".,;:!?" or (url[-1] == ")" and url.count("(") < url.count(")"))):
        tail, url = url[-1] + tail, url[:-1]
    return GONE + tail


def _tidy(line):
    """Mends what removing an address leaves: "Fonte: " at the end, " e " with nothing after it."""
    line = re.sub(r"[ \t]*:[ \t]*" + GONE + r"[ \t]*\.", ".", line)  # "Fonte: URL." ends the sentence
    line = re.sub(r"[ \t]*:[ \t]*" + GONE + r"[ \t]+(?=[A-ZÀ-Ý])", ". ", line)  # "Fonte: URL A parte"
    line = line.replace(GONE, "")
    before = None
    while before != line:
        before = line
        line = re.sub(r"\s*\((?:ver)?[\s,]*(?:no Voltaria)?\)", "", line)
        line = re.sub(r"[ \t]+(?:e|Ver|See)[ \t]*$", "", line)
        line = re.sub(r"[ \t]*:[ \t]*$", "", line)
        line = re.sub(r":\s*([,(])", lambda m: "," if m.group(1) == "," else " (", line)
        line = re.sub(r",\s*,", ",", line)
        line = re.sub(r"[,:]\s*\)", ")", line)
        line = re.sub(r"(?<=\S)[ \t]+([.,;)])", r"\1", line)
        line = re.sub(r"(?<=\S)[ \t]{2,}(?=\S)", " ", line)
        line = re.sub(r":[ \t]*\)", ")", line)
    return line.rstrip()


def _short_section(match):
    """5.1.2.1.1 is "5.1.2, ponto 1.1": never four levels in a row, however long the number is."""
    levels = match.group(0).split(".")
    return ", ponto ".join(".".join(levels[i:i + 3]) for i in range(0, len(levels), 3))


def scrub(text):
    """The text without web addresses, emails and bare domains (see the module docstring)."""
    out = []
    fence = None  # the marks that opened the block: only the same ones, as many or more, close it
    for line in text.split("\n"):
        if fence and re.fullmatch(rf"\s*{fence}{fence[0]}*\s*", line):
            fence = None
            continue
        if not fence and (opening := FENCE.match(line)):
            fence = opening[1] or opening[2]
            continue
        if fence and line.strip():
            line = "- " + line.strip()
        new = MD_LINK.sub(r"\1", line)
        new = REPO_PATH.sub("", new)
        new = CODE_URL.sub("", new)
        new = AUTOLINK.sub("", new)
        new = URL.sub(_drop_url, new)
        new = EMAIL_SENTENCE.sub("", new)
        new = EMAIL.sub("", new)
        new = DOMAIN_IN_PARENS.sub("", new)
        new = DOMAIN.sub(r"\1", new)
        new = SECTION.sub(_short_section, new)
        new = CAPS_NAME.sub(r"\1 \2", new)
        if new != line:
            new = _tidy(new)
            if re.fullmatch(r"\s*[-*]\s*", new):
                continue  # a list item that was only an address
        out.append(new)
    return "\n".join(out)


def scrub_json(value):
    """Facts without their `url` fields (a source keeps its name) and with their text scrubbed."""
    if isinstance(value, dict):
        kept = {k: scrub_json(v) for k, v in value.items() if k != "url"}
        return {k: v for k, v in kept.items() if v != {}}
    if isinstance(value, list):
        return [scrub_json(v) for v in value]
    if isinstance(value, str):
        return scrub(value)
    return value


def manifest_text(value, where=""):
    """(field, text) for each string of the manifest outside its link fields."""
    if isinstance(value, dict):
        for key, v in value.items():
            if key not in MANIFEST_LINKS:
                yield from manifest_text(v, f"{where}.{key}" if where else key)
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from manifest_text(v, f"{where}[{i}]")
    elif isinstance(value, str):
        yield where, value


def write_scrubbed(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if path.endswith(".json"):
        text = json.dumps(scrub_json(json.loads(text)), ensure_ascii=False, indent=2) + "\n"
    else:
        text = scrub(text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    if len(sys.argv) != 3 or not re.fullmatch(r"\d+\.\d+\.\d+", sys.argv[1]):
        sys.exit(__doc__.split("Usage: ")[1])
    version, out = sys.argv[1], sys.argv[2]
    if os.path.exists(out) and os.listdir(out):
        sys.exit(f"{out} is not empty")

    os.makedirs(os.path.join(out, ".claude-plugin"), exist_ok=True)
    with open("plugin/plugin.json", encoding="utf-8") as f:
        manifest = json.load(f)
    manifest = {"name": manifest.pop("name"), "version": version, **manifest}
    with open(os.path.join(out, ".claude-plugin", "plugin.json"), "w", encoding="utf-8") as f:
        f.write(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    manifest_problems = [f"plugin/plugin.json: {where}: {what} outside a link field, the directory refuses it"
                         for where, text in manifest_text(manifest)
                         for pattern, what in FORBIDDEN if pattern.search(text)]
    shutil.copyfile("site/static/icon-512.png", os.path.join(out, ".claude-plugin", "icon.png"))

    for name, path in skill_files().items():
        shutil.copytree(path.parent, os.path.join(out, "skills", name))
    # Only the facts the skills point to. knowledge/vehicles/ stays out: catalogo-ev has it, rendered.
    os.makedirs(os.path.join(out, "knowledge"))
    for name in sorted(os.listdir("knowledge")):
        if name.endswith(".json"):
            shutil.copyfile(os.path.join("knowledge", name), os.path.join(out, "knowledge", name))
    for src, dst in (("glossario.md", "glossario.md"), ("LICENSE", "LICENSE"), ("plugin/README.md", "README.md")):
        shutil.copyfile(src, os.path.join(out, dst))

    problems = manifest_problems
    for root, _, files in os.walk(out):
        for name in files:
            path = os.path.join(root, name)
            rel = os.path.relpath(path, out)
            if rel == os.path.join(".claude-plugin", "icon.png"):
                continue
            if name != "LICENSE" and not name.endswith(TEXT):
                problems.append(f"{rel}: not text, the directory holds it for review")
                continue
            if rel not in EXEMPT:
                write_scrubbed(path)
                with open(path, encoding="utf-8") as f:
                    for n, line in enumerate(f, 1):
                        for pattern, what in FORBIDDEN:
                            if pattern.search(line):
                                problems.append(f"{rel}:{n}: {what} left after the scrub, the directory refuses it")
            if os.path.getsize(path) > MAX_TEXT:
                problems.append(f"{rel}: over 256 KiB, the directory holds it for review")
    if problems:
        sys.exit("\n".join(problems))
    print(f"plugin {version} in {out}")


if __name__ == "__main__":
    main()
