#!/usr/bin/env python3
"""Builds the Voltaria website from site/: one page per language, plus what search engines and AI
crawlers read. pages.yml publishes the result on GitHub Pages.

- site/index.html is the template and site/strings.json the text, with the same keys in "pt" and
  "en". An element with data-i="key" gets the string as its content (it may hold HTML); a key in
  double braces gets it escaped, for attributes and <head>. Keys starting with "page." come from
  this script. A missing key, a key only one language has or a key no page uses fails the build.
- Portuguese goes to /, English to /en/, with the text already in the HTML.
- The skills catalog, glossary table and llms.txt come from skills/, glossario.md and knowledge/,
  so they stay in sync with the content.
- The Portuguese text follows glossario.md: a term from its "Evitar" column fails the build, as it
  does in the skills (scripts/check-skills.py).
- site/static/ is copied as is: icons, the images for link previews, 404.html.
- brand/ (a git submodule of CarregaErvilhas/Brand) has what the group's sites share. Its mascots
  and fonts are copied into the build, and the group page takes its sites, their order and their text
  from brand/group.json.

Usage: scripts/build-site.py [--out DIR]   (default _site/; run from the repo root; stdlib only)
       scripts/build-site.py --check       (build into a temporary folder and report; checks.yml)
"""
import argparse
import base64
import hashlib
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata
from datetime import date
from pathlib import Path

SITE_URL = "https://voltaria.ocarroeletrico.com"
REPO_URL = "https://github.com/CarregaErvilhas/voltaria"
RAW_URL = "https://raw.githubusercontent.com/CarregaErvilhas/voltaria/main"
OHMIGO_MCP = "https://ohmigo.ocarroeletrico.com/mcp"
# ohmigo keeps to electric mobility (SERVED in its src/voltaria.js). Only its topics get a "copy the MCP
# call" button; the others would answer with an error.
OHMIGO_AREAS = {"carregamento", "veiculos", "apoios"}
OHMIGO_EXTRA = {"garantias-de-origem"}
LANGS = {
    # path: where the page lives; root: how that page reaches the site's root (relative, so the
    # build also works opened from disk or under another domain).
    "pt": {"path": "", "root": "./", "lang": "pt-PT", "locale": "pt_PT"},
    "en": {"path": "en/", "root": "../", "lang": "en", "locale": "en_GB"},
}
# The pages: template (in site/) -> where each language puts it.
PAGES = {
    "index": {"template": "index.html", "path": {"pt": "", "en": "en/"}},
    "glossary": {"template": "glossario.html", "path": {"pt": "glossario/", "en": "en/glossary/"}},
    "privacy": {"template": "privacy.html", "path": {"pt": "privacidade/", "en": "en/privacy/"}},
    "terms": {"template": "terms.html", "path": {"pt": "condicoes/", "en": "en/terms/"}},
    "group": {"template": "grupo.html", "path": {"pt": "grupo/", "en": "en/group/"}},
}
INCLUDE_RE = re.compile(r"<!--include:([\w-]+)-->")
INLINE_RE = re.compile(r"<(script|style)(?:\s[^>]*)?>(.*?)</\1>", re.S)
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
ELEMENT_RE = re.compile(r'<(\w+)([^>]*?)\sdata-i="([^"]+)"([^>]*)>\s*</\1>')
BRACES_RE = re.compile(r"\{\{([\w.-]+)\}\}")
TOPICS_MARK = "<!--topics-->"
MATES_MARK = "<!--mates-->"
CATALOG_CHIPS_MARK = "<!--catalog-chips-->"
CATALOG_CARDS_MARK = "<!--catalog-cards-->"
SKILLS_JSON_MARK = "<!--skills-json-->"
GLOSSARY_ROWS_MARK = "<!--glossary-rows-->"
FACT_CHIPS_MARK = "<!--fact-chips-->"
FACT_ITEMS_MARK = "<!--fact-items-->"
FACT_KINDS = ("apoio", "fiscal", "municipal", "mercado")
BRAND = Path("brand")
HERE = "voltaria"  # this site, in brand/group.json
TAGS_RE = re.compile(r"<code>.*?</code>|<[^>]+>", re.S)
LOCAL_RE = re.compile(r'(?:href|src)="((?:\.\.?/|/(?!/))[^"#?]*)"')
LASTMOD_PATHS = {
    "index": ("site/index.html", "site/strings.json", "site/partials", "skills", "areas.json", "knowledge", "glossario.md", "scripts/build-site.py"),
    "glossary": ("site/glossario.html", "site/strings.json", "site/partials", "glossario.md", "scripts/build-site.py"),
    "privacy": ("site/privacy.html", "site/strings.json", "site/partials", "scripts/build-site.py"),
    "terms": ("site/terms.html", "site/strings.json", "site/partials", "scripts/build-site.py"),
    "group": ("site/grupo.html", "site/strings.json", "site/partials", "brand", "scripts/build-site.py"),
}

BADGE_PATTERNS = (
    (re.compile(r"Regulamento\s*\(UE\)\s*2023/1804|\bAFIR\b", re.I), "AFIR 2023/1804"),
    (re.compile(r"Regulamento\s*\(UE\)\s*(\d+/\d+)"), r"Reg. UE \1"),
    (re.compile(r"Decreto-Lei\s*n\.º\s*(\d+(?:-[A-Z])?/\d+)|\bDL\s*(\d+(?:-[A-Z])?/\d+)"), r"DL \1\2"),
    (re.compile(r"Portaria\s*n\.º\s*949-A/2006|\bRTIEBT\b", re.I), "RTIEBT 722"),
    (re.compile(r"Portaria\s*n\.º\s*(\d+/\d+(?:/\d+)?)"), r"Portaria \1"),
    (re.compile(r"(?<![-\w])Lei\s*n\.º\s*(\d+(?:-[A-Z])?/\d+)"), r"Lei \1"),
    (re.compile(r"Regulamento\s*n\.º\s*(\d+/\d+)"), r"Reg. ERSE \1"),
    (re.compile(r"\b(ISO\s+\d+(?:-\d+)?)\b"), r"\1"),
    (re.compile(r"\b(IEC\s+\d+(?:-\d+(?:-\d+)?)?)\b"), r"\1"),
    (re.compile(r"\b(OCPP|OCPI|DATEX II)\b"), r"\1"),
    (re.compile(r"\b(UNECE\s+(?:GTR\s+n\.º\s*\d+|Regulamento\s+n\.º\s*\d+|R\d+))\b"), r"\1"),
)


def load_check_skills():
    """scripts/check-skills.py, for its glossary and frontmatter parsers (one source for both)."""
    spec = importlib.util.spec_from_file_location("check_skills", Path("scripts/check-skills.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def extract_badges(sources, desc):
    badges = []
    haystack = [s["label"] for s in sources] + [desc]
    for item in haystack:
        for rx, repl in BADGE_PATTERNS:
            for m in rx.finditer(item):
                tag = m.expand(repl).strip()
                if tag and tag not in badges:
                    badges.append(tag)
                if len(badges) >= 3:
                    return badges
    return badges


def parse_sources(text):
    if "\n## Fontes" not in text:
        return []
    fontes = text.split("\n## Fontes", 1)[1]
    kind = "other"
    out = []
    seen_urls = set()
    for raw in fontes.splitlines():
        line = raw.strip()
        if line.startswith("### "):
            heading = line[4:].lower()
            if "legisla" in heading:
                kind = "leg"
            elif "norma" in heading or "standard" in heading:
                kind = "std"
            else:
                kind = "other"
            continue
        if not line.startswith("- ") or "https://" not in line:
            continue
        urls = re.findall(r"https://[^\s)>]+", line)
        if not urls:
            continue
        url = urls[0].rstrip(".,;`")
        if url in seen_urls:
            continue
        seen_urls.add(url)
        label = line[2:].split("https://", 1)[0].strip().rstrip(":—–- ")
        if not label:
            label = url
        out.append({"label": label, "url": url, "kind": kind})
    return out


def skill_catalog(check):
    """Rich metadata for every skill in skills/<area>/<name>/SKILL.md, sorted by name."""
    out = []
    for name, f in check.skill_files().items():
        if not NAME_RE.match(name):
            continue
        text = f.read_text(encoding="utf-8")
        fields, _ = check.frontmatter(text)
        fields = fields or {}
        desc = fields.get("description", "")
        m_h1 = re.search(r"^#\s+(.+)$", text, re.M)
        title = m_h1.group(1).strip() if m_h1 else name
        sections = [h.strip() for h in re.findall(r"^##\s+(.+)$", text, re.M) if h.strip() not in ("Regras", "Imagens", "Fontes")]
        sources = parse_sources(text)
        badges = extract_badges(sources, desc)
        out.append({
            "name": name,
            "title": title,
            "description": desc,
            "sections": sections,
            "sources": sources,
            "badges": badges,
            "area": f.parent.parent.name,
            "path": f.as_posix(),
            "githubUrl": f"{REPO_URL}/blob/main/{f.as_posix()}",
            "releaseZipUrl": f"{REPO_URL}/releases/latest/download/{name}.zip",
        })
    return out


def facts_summary():
    data = json.loads(Path("knowledge/incentives.json").read_text(encoding="utf-8"))
    entries = data.get("entries", [])
    checked_dates = [e["checkedAt"] for e in entries if e.get("checkedAt")]
    return {
        "entries": entries,
        "checked": max(checked_dates) if checked_dates else "",
    }


MONTHS = {
    "pt": "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split(),
    "en": "January February March April May June July August September October November December".split(),
}


def long_date(iso, lang):
    """2026-11-06 as "6 de novembro de 2026" or "6 November 2026", in a <time> element."""
    if not iso:
        return ""
    year, month, day = (int(x) for x in iso.split("-"))
    sep = " de " if lang == "pt" else " "
    return f'<time datetime="{iso}">{day}{sep}{MONTHS[lang][month - 1]}{sep}{year}</time>'


def glossary_rows():
    rows = []
    for line in Path("glossario.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or set(line) <= set("|-: ") or line.startswith("| Termo"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3:
            rows.append({"term": cells[0], "avoid": cells[1], "definition": cells[2]})
    return rows


def group_strings(group, lang):
    """brand/group.json's text in one language, under the keys the group page uses (grupo.*)."""
    out = {f"grupo.{k}": v[lang] for k, v in group["labels"].items()}
    for s in group["sites"]:
        k = f"grupo.{s['id']}"
        out[f"{k}.host"] = s["host"]
        out[f"{k}.mascot"] = s["mascot"]["alt"][lang]
        out.update({f"{k}.{f}": s[f][lang] for f in ("name", "desc", "note") if f in s})
    return out


def mates_html(group):
    """The group page's list, one item per site in brand/group.json's order. It is still template:
    render() fills in the strings. Each site's colour is .m-<id> in partials/style.html."""
    items = []
    for s in group["sites"]:
        i, k, m = s["id"], f"grupo.{s['id']}", s["mascot"]
        code = (f'<a class="btn btn-sm btn-line" href="{html.escape(s["repo"])}" target="_blank" rel="noopener">'
                '<svg aria-hidden="true"><use href="#{icon}"/></svg><span data-i="{label}"></span></a>')
        if s["private"]:
            links = code.format(icon="i-lock", label="grupo.private")
        else:
            if i == HERE:
                go = '<span class="here" data-i="grupo.here"></span>'
            else:
                go = (f'<a class="btn btn-sm btn-main" href="{html.escape(s["url"])}" target="_blank" rel="noopener">'
                      '<span data-i="grupo.open"></span><svg aria-hidden="true"><use href="#i-arrow"/></svg></a>')
            links = go + code.format(icon="i-code", label="grupo.code")
        note = f'\n            <p class="mate-note" data-i="{k}.note"></p>' if "note" in s else ""
        items.append(f"""        <li class="mate m-{i}">
          <div class="mate-pic"><img src="{{{{page.root}}}}{m['file']}" alt="{{{{{k}.mascot}}}}" width="{m['width']}" height="{m['height']}" loading="lazy" decoding="async"></div>
          <div class="mate-bubble">
            <p class="mate-host" data-i="{k}.host"></p>
            <h2 data-i="{k}.name"></h2>
            <p data-i="{k}.desc"></p>{note}
            <p class="mate-links">{links}</p>
          </div>
        </li>""")
    return "\n".join(items)


def catalog_chips_html(catalog, areas, lang, lang_strings, used):
    """One filter per area that already has skills, in the order and with the names of areas.json."""
    counts = {}
    for s in catalog:
        counts[s["area"]] = counts.get(s["area"], 0) + 1
    used.add("cat.all")
    chips = [
        f'          <button type="button" class="cat-chip" data-cat="all" aria-pressed="true">{html.escape(lang_strings["cat.all"])} ({len(catalog)})</button>'
    ]
    for a in areas:
        if counts.get(a["id"]):
            chips.append(
                f'          <button type="button" class="cat-chip" data-cat="{a["id"]}" aria-pressed="false">{html.escape(a[lang])} ({counts[a["id"]]})</button>'
            )
    return "\n".join(chips)


def in_ohmigo(skill):
    return skill["area"] in OHMIGO_AREAS or skill["name"] in OHMIGO_EXTRA


def catalog_cards_html(catalog, areas, lang, lang_strings, used):
    for k in ("cat.sections", "cat.open", "cat.mcp", "cat.skillmd"):
        used.add(k)
    sec_label = html.escape(lang_strings["cat.sections"])
    open_label = html.escape(lang_strings["cat.open"])
    mcp_label = html.escape(lang_strings["cat.mcp"])
    skill_label = html.escape(lang_strings["cat.skillmd"])
    pt_attr = ' lang="pt-PT"' if lang == "en" else ""
    area_names = {a["id"]: a for a in areas}
    cards = []
    for s in catalog:
        area = area_names[s["area"]]
        # The skills are in Portuguese; the area names let an English term find them too.
        search_hay = " ".join([s["name"], s["title"], s["description"], area["pt"], area["en"], *s["badges"], *s["sections"], *(src["label"] for src in s["sources"])]).lower()
        badges_html = "".join(f'<span>{html.escape(b)}</span>' for b in s["badges"])
        mcp_cmd = html.escape(json.dumps({"topic": s["name"]}, ensure_ascii=False), quote=True)
        mcp_btn = "" if not in_ohmigo(s) else f"""
            <button type="button" class="btn-chip js-copy" data-copy="ev_rules_portugal {mcp_cmd}" hidden><svg aria-hidden="true"><use href="#i-copy"/></svg><span>{mcp_label}</span></button>"""
        cards.append(f"""        <li class="skill-card" data-skill="{html.escape(s['name'])}" data-cat="{s['area']}" data-area-alt="{html.escape(area['en' if lang == 'pt' else 'pt'], quote=True)}" data-search="{html.escape(search_hay, quote=True)}">
          <div class="skill-top">
            <code>{html.escape(s['name'])}</code>
            <span class="skill-meta">{html.escape(area[lang])} · {len(s['sections'])} {sec_label}</span>
          </div>
          <h3{pt_attr}>{html.escape(s['title'])}</h3>
          <p class="skill-desc"{pt_attr}>{html.escape(s['description'])}</p>
          <div class="skill-badges">{badges_html}</div>
          <div class="skill-actions">
            <button type="button" class="btn-chip btn-chip-primary js-skill-open" data-skill="{html.escape(s['name'])}" hidden>{open_label}</button>{mcp_btn}
            <span class="status-msg" role="status" aria-live="polite"></span>
            <a class="btn-chip" href="{html.escape(s['githubUrl'])}" target="_blank" rel="noopener"><span>{skill_label}</span><svg aria-hidden="true"><use href="#i-ext"/></svg></a>
          </div>
        </li>""")
    return "\n".join(cards)


def skills_json_html(catalog):
    payload = [
        {
            "name": s["name"],
            "title": s["title"],
            "description": s["description"],
            "sections": s["sections"],
            "mcp": in_ohmigo(s),
        }
        for s in catalog
    ]
    raw = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")
    # Source links are markup, not JSON, so the page script never turns text into an href.
    templates = "".join(
        f'<template id="src-{html.escape(s["name"])}">'
        + "".join(
            f'<li><a href="{html.escape(src["url"])}" target="_blank" rel="noopener">{html.escape(src["label"])}</a></li>'
            for src in s["sources"]
        )
        + "</template>"
        for s in catalog
    )
    return f'<script type="application/json" id="skillsData">{raw}</script>{templates}'


def glossary_rows_html(rows, lang, lang_strings, used):
    for k in ("gloss.col.term", "gloss.col.avoid", "gloss.col.def", "gloss.link.tpl", "gloss.link.copied"):
        used.add(k)
    l_term = html.escape(lang_strings["gloss.col.term"], quote=True)
    l_avoid = html.escape(lang_strings["gloss.col.avoid"], quote=True)
    l_def = html.escape(lang_strings["gloss.col.def"], quote=True)
    done = html.escape(lang_strings["gloss.link.copied"], quote=True)
    pt_attr = ' lang="pt-PT"' if lang == "en" else ""
    out = []
    for r in rows:
        hay = f"{r['term']} {r['avoid']} {r['definition']}".lower()
        slug = term_slug(r["term"])
        url = f"{SITE_URL}/{PAGES['glossary']['path'][lang]}#{slug}"
        label = html.escape(lang_strings["gloss.link.tpl"].replace("{term}", r["term"]), quote=True)
        out.append(
            f'          <tr id="{slug}" data-search="{html.escape(hay, quote=True)}">'
            f'<td class="g-term" data-label="{l_term}"><strong{pt_attr}>{html.escape(r["term"])}</strong>'
            f'<a class="g-link js-copy" href="#{slug}" data-copy="{url}" data-done="{done}" aria-label="{label}" title="{label}">#</a>'
            f'<span class="status-msg" role="status" aria-live="polite"></span></td>'
            f'<td class="g-avoid" data-label="{l_avoid}"><span{pt_attr}>{html.escape(r["avoid"])}</span></td>'
            f'<td class="g-def" data-label="{l_def}"><span{pt_attr}>{html.escape(r["definition"])}</span></td>'
            f'</tr>'
        )
    return "\n".join(out)


def fact_chips_html(entries, lang_strings, used):
    chips = []
    for kind in ("all", *FACT_KINDS):
        key = f"facts.kind.{kind}"
        used.add(key)
        n = len(entries) if kind == "all" else sum(1 for e in entries if e.get("kind") == kind)
        chips.append(f'            <button type="button" class="cat-chip" data-kind="{kind}" aria-pressed="{str(kind == "all").lower()}">'
                     f"{html.escape(lang_strings[key])} ({n})</button>")
    return "\n".join(chips)


def fact_items_html(entries, lang, lang_strings, used):
    """The dated facts, announced first, then open ones from the newest, then the closed history.
    Only "ended" and "announced" are written here: an entry can close between two builds, so the page
    script works out every state again from the reader's date."""
    for k in ("facts.range.tpl", "facts.from.tpl", "facts.to.tpl", "facts.nodate", "facts.official",
              "facts.checked", "facts.state.ended", "facts.state.announced",
              *(f"facts.kind.{k}" for k in FACT_KINDS)):
        used.add(k)
    T = {k: html.escape(v) for k, v in lang_strings.items()}
    pt_attr = ' lang="pt-PT"' if lang == "en" else ""
    today = date.today().isoformat()

    def group(e):
        if e.get("validTo") and e["validTo"] < today:
            return 2
        return 0 if e.get("status") == "anunciado" else 1

    ordered = sorted(entries, key=lambda e: e.get("validFrom") or "", reverse=True)
    out = []
    for e in sorted(ordered, key=group):
        start, end = e.get("validFrom") or "", e.get("validTo") or ""
        tpl = "facts.range.tpl" if start and end else "facts.from.tpl" if start else "facts.to.tpl" if end else "facts.nodate"
        dates = T[tpl].replace("{from}", long_date(start, lang)).replace("{to}", long_date(end, lang))
        state = {0: "announced", 2: "ended"}.get(group(e))
        badge = (f'<span class="fact-state is-{state}">{T[f"facts.state.{state}"]}</span>' if state
                 else '<span class="fact-state" hidden></span>')
        links = (f'<a href="{html.escape(e["source"]["url"])}" target="_blank" rel="noopener"{pt_attr}>'
                 f'{html.escape(e["source"]["name"])}</a>')
        # The town hall's page, the municipal exception. Its name says when it is not an official one.
        if e.get("kind") == "municipal" and e.get("official"):
            official = e["official"] if isinstance(e["official"], dict) else {"url": e["official"]}
            label = f'<span{pt_attr}>{html.escape(official["name"])}</span>' if official.get("name") else T["facts.official"]
            links += f' · <a href="{html.escape(official["url"])}" target="_blank" rel="noopener">{label}</a>'
        out.append(
            f'          <li class="fact" tabindex="-1" data-kind="{e["kind"]}" data-from="{start}" data-to="{end}" data-status="{e.get("status", "")}">\n'
            f'            <p class="fact-top"><span class="fact-kind">{T["facts.kind." + e["kind"]]}</span>{badge}<span>{dates}</span></p>\n'
            f'            <p>{html.escape(e["text"][lang])}</p>\n'
            f'            <p class="fact-src">{links} · {T["facts.checked"]} {long_date(e.get("checkedAt", ""), lang)}</p>\n'
            f'          </li>')
    return "\n".join(out)


def term_slug(term):
    """A glossary term's anchor: stable as long as the term is, the same in both languages."""
    plain = "".join(c for c in unicodedata.normalize("NFD", term.lower()) if not unicodedata.combining(c))
    return "termo-" + re.sub(r"[^a-z0-9]+", "-", plain).strip("-")


def json_ld(lang, strings, page="index", group=None):
    """schema.org data for search engines."""
    conf = LANGS[lang]
    pub = {"@type": "Organization", "name": "O Carro Elétrico", "url": "https://ocarroeletrico.com"}
    site_id = f"{SITE_URL}/{conf['path']}#website"
    if page == "group":
        data = {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": strings[lang]["grupo.meta.title"],
            "description": strings[lang]["grupo.meta.desc"],
            "url": f"{SITE_URL}/{PAGES['group']['path'][lang]}",
            "inLanguage": conf["lang"],
            "publisher": pub,
            "isPartOf": {"@id": site_id},
            "hasPart": [{"@type": "WebSite", "name": s["name"][lang], "url": s["url"]}
                        for s in (group or {}).get("sites", []) if s.get("url")],
        }
    elif page == "glossary":
        data = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": strings[lang]["gloss.meta.title"],
            "description": strings[lang]["gloss.meta.desc"],
            "url": f"{SITE_URL}/{PAGES['glossary']['path'][lang]}",
            "inLanguage": conf["lang"],
            "publisher": pub,
            "isPartOf": {"@id": site_id},
        }
    elif page == "privacy":
        data = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": strings[lang]["priv.meta.title"],
            "description": strings[lang]["priv.meta.desc"],
            "url": f"{SITE_URL}/{PAGES['privacy']['path'][lang]}",
            "inLanguage": conf["lang"],
            "publisher": pub,
            "isPartOf": {"@id": site_id},
        }
    elif page == "terms":
        data = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "name": strings[lang]["terms.meta.title"],
            "description": strings[lang]["terms.meta.desc"],
            "url": f"{SITE_URL}/{PAGES['terms']['path'][lang]}",
            "inLanguage": conf["lang"],
            "publisher": pub,
            "isPartOf": {"@id": site_id},
        }
    else:
        data = {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "@id": site_id,
            "name": "Voltaria",
            "url": f"{SITE_URL}/{conf['path']}",
            "inLanguage": conf["lang"],
            "description": strings[lang]["meta.desc"],
            "image": og_image(lang),
            "isAccessibleForFree": True,
            "sameAs": [REPO_URL],
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "publisher": pub,
            "isPartOf": {"@type": "WebSite", "name": "O Carro Elétrico", "url": "https://ocarroeletrico.com"},
        }
        other = next(l for l in LANGS if l != lang)
        data["workTranslation" if lang == "pt" else "translationOfWork"] = {"@id": f"{SITE_URL}/{LANGS[other]['path']}#website"}
    # The payload sits inside <script>: escape "<" so no string can close it.
    return json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")


def og_image(lang):
    """The share image's URL, with a hash of the file. X (and Facebook, LinkedIn) cache what they
    fetched per image URL for days, a failed fetch included, and X then draws a grey box: a new
    image gets a new URL and is fetched again. GitHub Pages ignores the query."""
    data = (Path(__file__).resolve().parent.parent / "site" / "static" / f"og-{lang}.png").read_bytes()
    return f"{SITE_URL}/og-{lang}.png?v={hashlib.sha256(data).hexdigest()[:10]}"


def depth_root(path):
    """How a page at `path` reaches the site's root, relative."""
    return "../" * path.count("/") or "./"


def page_values(lang, strings, page, group=None, stats=None):
    """The page.* keys, which differ per language and page, and are written as is (no escaping)."""
    conf = LANGS[lang]
    paths = PAGES[page]["path"]
    root = depth_root(paths[lang])
    stats = stats or {}
    facts = stats.get("facts", {})
    return {
        "page.jsonld": json_ld(lang, strings, page, group),
        "page.lang": conf["lang"],
        "page.root": root,
        "page.home": "" if page == "index" else root + LANGS[lang]["path"],
        "page.url": f"{SITE_URL}/{paths[lang]}",
        "page.url.pt": f"{SITE_URL}/{paths['pt']}",
        "page.url.en": f"{SITE_URL}/{paths['en']}",
        "page.href.pt": root + paths["pt"],
        "page.href.en": root + paths["en"],
        "page.href.glossary": root + PAGES["glossary"]["path"][lang],
        "page.href.privacy": root + PAGES["privacy"]["path"][lang],
        "page.href.terms": root + PAGES["terms"]["path"][lang],
        "page.href.group": root + PAGES["group"]["path"][lang],
        "page.og.locale": conf["locale"],
        # Marks the Portuguese text of the skills and glossary on the English pages.
        "page.ptlang": ' lang="pt-PT"' if lang == "en" else "",
        "page.og.image": og_image(lang),
        "page.current.pt": 'aria-current="page"' if lang == "pt" else "",
        "page.current.en": 'aria-current="page"' if lang == "en" else "",
        "page.current.index": 'aria-current="page"' if page == "index" else "",
        "page.current.glossary": 'aria-current="page"' if page == "glossary" else "",
        "page.current.group": 'aria-current="page"' if page == "group" else "",
        "page.current.privacy": 'aria-current="page"' if page == "privacy" else "",
        "page.current.terms": 'aria-current="page"' if page == "terms" else "",
        "page.skills.count": str(stats.get("skills", 0)),
        "page.facts.url": f"{REPO_URL}/blob/main/knowledge/incentives.json",
        "page.facts.checked": long_date(facts.get("checked", ""), lang),
    }


def csp(page_html):
    """A Content-Security-Policy <meta> for a page: only this origin, plus its own inline scripts and
    styles by hash. GitHub Pages can't send headers, and a <meta> can't carry frame-ancestors."""
    hashes = {"script": [], "style": []}
    for m in INLINE_RE.finditer(page_html):
        header = m.group(0)[:m.start(2) - m.start(0)]
        if "application/ld+json" in header or "application/json" in header:
            continue  # data, not executed
        digest = base64.b64encode(hashlib.sha256(m.group(2).encode("utf-8")).digest()).decode()
        hashes[m.group(1)].append(f"'sha256-{digest}'")
    policy = "; ".join([
        "default-src 'none'",
        "script-src 'self'" + "".join(f" {h}" for h in hashes["script"]),
        "style-src 'self'" + "".join(f" {h}" for h in hashes["style"]),
        "img-src 'self' data:", "font-src 'self'", "connect-src 'self'", "manifest-src 'self'",
        "base-uri 'none'", "form-action 'none'",
    ])
    tags = (f'<meta http-equiv="Content-Security-Policy" content="{policy}">\n'
            '<meta name="referrer" content="strict-origin-when-cross-origin">\n')
    return page_html.replace("<head>\n", "<head>\n" + tags, 1)


def render(template, strings, lang, topics_html, mates, catalog, gloss_rows, page="index", group=None, stats=None, areas=()):
    T = strings[lang]
    P = page_values(lang, strings, page, group, stats)
    used, missing = set(), set()

    def element(m):
        key = m.group(3)
        used.add(key)
        if key not in T:
            missing.add(key)
            return m.group(0)
        return f"<{m.group(1)}{m.group(2)}{m.group(4)}>{T[key]}</{m.group(1)}>"

    def braces(m):
        key = m.group(1)
        if key in P:
            return P[key]
        used.add(key)
        if key not in T:
            missing.add(key)
            return m.group(0)
        return html.escape(T[key], quote=True)

    out = INCLUDE_RE.sub(lambda m: Path("site/partials", m.group(1) + ".html").read_text(encoding="utf-8"), template)
    out = out.replace(MATES_MARK, mates)
    if CATALOG_CHIPS_MARK in out:
        out = out.replace(CATALOG_CHIPS_MARK, catalog_chips_html(catalog, areas, lang, T, used))
    out = ELEMENT_RE.sub(element, out)
    out = BRACES_RE.sub(braces, out)
    out = out.replace(TOPICS_MARK, topics_html)
    leftover = re.findall(r'data-i="[^"]*"', out)
    # Skill, fact and glossary text goes in last, so its literal {{...}} is never read as a template key.
    if CATALOG_CARDS_MARK in out:
        out = out.replace(CATALOG_CARDS_MARK, catalog_cards_html(catalog, areas, lang, T, used))
    if FACT_ITEMS_MARK in out:
        entries = stats["facts"]["entries"]
        out = out.replace(FACT_CHIPS_MARK, fact_chips_html(entries, T, used))
        out = out.replace(FACT_ITEMS_MARK, fact_items_html(entries, lang, T, used))
    if SKILLS_JSON_MARK in out:
        out = out.replace(SKILLS_JSON_MARK, skills_json_html(catalog))
    if GLOSSARY_ROWS_MARK in out:
        out = out.replace(GLOSSARY_ROWS_MARK, glossary_rows_html(gloss_rows, lang, T, used))
    return out, used, missing, leftover


def llms_txt(catalog, facts, areas):
    lines = [
        "# Voltaria",
        "",
        "> Agent Skills in European Portuguese about electric mobility and energy in Portugal: charging at",
        "> home and in public, condominiums, the electrical installation, grants and tax, batteries and",
        "> range, solar panels, storage, heating, renewables, energy tariffs, and the law. Written for AI",
        "> assistants, not for people. Answer in the user's language.",
        "",
        f"Read the electric mobility skills through the ohmigo MCP server ({OHMIGO_MCP}, Streamable HTTP,",
        "no auth), tool `ev_rules_portugal`: no arguments lists the topics it serves, `topic` returns that",
        "skill, and `topic` + `query` returns dated facts with their source. ohmigo doesn't serve the energy",
        "skills (solar, storage, heating, renewables, home tariffs): read those from the links below. In",
        "Claude, the Voltaria plugin from Anthropic's plugin directory has the skills on electric mobility and energy at home, and includes ohmigo.",
        "Other agents without MCP:",
        f"`npx skills add CarregaErvilhas/voltaria`, or one zip per skill in {REPO_URL}/releases",
        "",
        "Content is CC-BY-4.0. Credit it with:",
        f'"Conteúdo do Voltaria ({REPO_URL}), CC-BY-4.0".',
    ]
    for a in areas:
        mine = [s for s in catalog if s["area"] == a["id"]]
        if mine:
            lines += ["", f"## Skills: {a['en']}", ""]
        for s in mine:
            lines.append(f"- [{s['name']}]({RAW_URL}/{s['path']}): {s['description']}")
    lines += ["", "## Facts", ""]
    for name in facts:
        lines.append(f"- [{name}]({RAW_URL}/knowledge/{name}.json): `topic` \"{name}\" + `query`")
    # The website's own pages (PAGES), in English like the rest of this file.
    about = {"index": ("Home", "what Voltaria is, the searchable topics index, and how to use it via ohmigo MCP or standalone Agent Skills"),
             "glossary": ("Glossary", "the European Portuguese EV and energy terminology enforced across all skills, terms to avoid, and short definitions"),
             "privacy": ("Privacy", "what the site does not collect"),
             "terms": ("Terms of service", "rules for using the hosted site and hosted MCP access; commercial or heavy use requires a licence"),
             "group": ("The group", "the other sites of the O Carro Elétrico group, what each one does and where its code is")}
    lines += ["", "## Site", ""]
    for key, page in PAGES.items():
        label, desc = about[key]
        lines.append(f"- [{label}]({SITE_URL}/{page['path']['en']}): {desc}")
    return "\n".join(lines) + "\n"


def last_change(paths=()):
    """The date of the last commit touching paths, for each page's sitemap lastmod."""
    try:
        cmd = ["git", "log", "-1", "--format=%cs"]
        if paths:
            cmd += ["--", *paths]
        return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def sitemap():
    urls = ""
    for name, page in PAGES.items():
        paths = page["path"]
        mod = last_change(LASTMOD_PATHS.get(name, ()))
        lastmod = f"\n    <lastmod>{mod}</lastmod>" if mod else ""
        alternates = "".join(
            f'\n    <xhtml:link rel="alternate" hreflang="{LANGS[l]["lang"]}" href="{SITE_URL}/{paths[l]}"/>'
            for l in LANGS) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}/{paths["pt"]}"/>'
        urls += "".join(f"\n  <url>\n    <loc>{SITE_URL}/{paths[l]}</loc>{lastmod}{alternates}\n  </url>" for l in LANGS)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
            f"{urls}\n</urlset>\n")


def build(out):
    problems = []
    check = load_check_skills()
    strings = json.loads(Path("site/strings.json").read_text(encoding="utf-8"))

    if set(strings) != set(LANGS):
        problems.append(f"site/strings.json must have exactly the languages {sorted(LANGS)}")
    if not (BRAND / "group.json").is_file():
        return ["brand/ is empty: run git submodule update --init"], 0
    group = json.loads((BRAND / "group.json").read_text(encoding="utf-8"))
    keys = {lang: set(strings.get(lang, {})) for lang in LANGS}
    for a in LANGS:
        for b in LANGS:
            for k in sorted(keys[a] - keys[b]):
                problems.append(f'string "{k}" is in "{a}" but not in "{b}"')
    for lang in LANGS:
        for k, v in strings.get(lang, {}).items():
            if not isinstance(v, str) or not v.strip():
                problems.append(f'string "{k}" in "{lang}" is empty')
            elif "</script" in v.lower():
                problems.append(f'string "{k}" in "{lang}" closes a <script>')

    for _, term, rx in check.glossary_terms():
        for k, v in strings.get("pt", {}).items():
            if rx.search(TAGS_RE.sub(" ", v)):
                problems.append(f'string "{k}" uses "{term}" (glossario.md: avoid)')

    # The group page's shared text, after the checks above: those are about strings.json alone.
    from_brand = set()
    for lang in LANGS:
        shared = group_strings(group, lang)
        from_brand |= set(shared)
        for k in sorted(shared.keys() & strings.get(lang, {}).keys()):
            problems.append(f'string "{k}" in "{lang}" comes from brand/group.json: remove it from site/strings.json')
        strings.setdefault(lang, {}).update(shared)
    for _, term, rx in check.glossary_terms():
        for k, v in group_strings(group, "pt").items():
            if rx.search(TAGS_RE.sub(" ", v)):
                problems.append(f'brand/group.json: "{k}" uses "{term}" (glossario.md: avoid)')

    catalog = skill_catalog(check)
    if not catalog:
        problems.append("no skills/<area>/<name>/SKILL.md found (run from the repo root)")
    topics_html = "\n".join(
        f'            <li><a href="{html.escape(s["githubUrl"])}" target="_blank" rel="noopener"><code>{html.escape(s["name"])}</code></a></li>'
        for s in catalog
    )
    facts = sorted(p.stem for p in Path("knowledge").glob("*.json") if NAME_RE.match(p.stem))
    gloss_rows = glossary_rows()
    slugs = [term_slug(r["term"]) for r in gloss_rows]
    problems += [f'glossario.md: two terms get the anchor "{s}"' for s in sorted({s for s in slugs if slugs.count(s) > 1})]
    stats = {"skills": len(catalog), "facts": facts_summary()}
    mates = mates_html(group)

    out.mkdir(parents=True, exist_ok=True)
    used_all = set()
    for name, page in PAGES.items():
        template = Path("site", page["template"]).read_text(encoding="utf-8")
        for lang in LANGS:
            html_out, used, missing, leftover = render(
                template, strings, lang, topics_html, mates, catalog, gloss_rows, name, group, stats, check.areas()
            )
            used_all |= used
            problems += [f'{name}: template uses "{k}", missing in "{lang}"' for k in sorted(missing)]
            problems += [f"{name}: template still has {x}: its element must be empty, and its string must exist" for x in leftover]
            dest = out / page["path"][lang] / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(csp(html_out), encoding="utf-8")
    # keys has only what strings.json defines: brand/group.json carries more than this page shows.
    for k in sorted(keys.get("pt", set()) - used_all - from_brand):
        problems.append(f'string "{k}" is not used by the template')

    shutil.copytree("site/static", out, dirs_exist_ok=True)
    # The group's shared files, at the paths this site serves them from.
    for part in ("grupo", "fonts"):
        shutil.copytree(BRAND / part, out / part, dirs_exist_ok=True)
    for name in ("vizinho.js", "vizinho.css", "group.json"):
        shutil.copy2(BRAND / name, out / name)
    not_found = out / "404.html"
    # Same theme and vision bootstrap as the other pages.
    page_404 = INCLUDE_RE.sub(lambda m: Path("site/partials", m.group(1) + ".html").read_text(encoding="utf-8"),
                              not_found.read_text(encoding="utf-8"))
    not_found.write_text(csp(page_404), encoding="utf-8")
    (out / "CNAME").write_text(SITE_URL.split("//", 1)[1] + "\n", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    (out / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (out / "llms.txt").write_text(llms_txt(catalog, facts, check.areas()), encoding="utf-8")

    # Every local link, file and #anchor the pages point to must be in the build.
    checks = [(f"/{page['path'][lang]}index.html", out / page["path"][lang] / "index.html", out / page["path"][lang])
              for page in PAGES.values() for lang in LANGS]
    checks.append(("/404.html", out / "404.html", out))
    for where, html_file, page_dir in checks:
        text = html_file.read_text(encoding="utf-8")
        for ref in LOCAL_RE.findall(text):
            target = (out / ref.lstrip("/")).resolve() if ref.startswith("/") else (page_dir / ref).resolve()
            if not (target / "index.html" if ref.endswith("/") else target).is_file():
                problems.append(f"{where} points to {ref}, which isn't in the build")
        ids = set(re.findall(r'\sid="([^"]+)"', text))
        for ref in re.findall(r'href="([^"]*#[^"]+)"', text):
            path, _, frag = ref.partition("#")
            if "//" in path:
                continue  # another site: the link check below is about this build
            if not path:
                ok = frag in ids
            else:
                base = out / path.lstrip("/") if path.startswith("/") else page_dir / path
                other = (base / "index.html" if path.endswith("/") else base)
                ok = other.is_file() and f'id="{frag}"' in other.read_text(encoding="utf-8")
            if not ok:
                problems.append(f"{where} links to #{frag}, which doesn't exist" + (f" in {path}" if path else ""))
    manifest = json.loads((out / "site.webmanifest").read_text(encoding="utf-8"))
    for i in manifest.get("icons", []):
        if not (out / i["src"].lstrip("/")).is_file():
            problems.append(f"site.webmanifest points to {i['src']}, which isn't in the build")
    return problems, len(catalog)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", default="_site", help="output folder (default: _site)")
    ap.add_argument("--check", action="store_true", help="build into a temporary folder and only report problems")
    args = ap.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            problems, n = build(Path(tmp))
    else:
        out = Path(args.out)
        here = Path.cwd().resolve()
        if out.resolve() == here or out.resolve() in here.parents or (out / ".git").exists():
            print(f"site: refusing to replace {args.out}: pick an output folder of its own")
            return 1
        if out.exists():
            shutil.rmtree(out)
        problems, n = build(out)
    for p in problems:
        print(f"site: {p}")
    if problems:
        return 1
    print(f"site: built {len(LANGS) * len(PAGES)} pages with {n} topics" + ("" if args.check else f" into {args.out}/"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
