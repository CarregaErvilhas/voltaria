#!/usr/bin/env python3
"""Checks knowledge/incentives.json.

Fails when an entry has no id, a repeated id, no pt+en text, no https source.url or source.name,
no checkedAt, a bad date, validTo before validFrom, a checkedAt in the future, a Fundo Ambiental
entry without series/edition, or a municipal entry without municipality, benefit and official.url.

An entry with "status": "anunciado" is an announced support that is not open yet: it does not
count as in force, and its validFrom, if set, must be in the future.

Warns (does not fail) about entries still in force whose checkedAt is older than --max-age days:
those are the ones a consumer marks as stale.

Usage: scripts/check-knowledge.py [--max-age DAYS] [--today YYYY-MM-DD]
"""
import argparse
import datetime as dt
import importlib.util
import json
import sys
import urllib.parse
from pathlib import Path

KINDS = {"apoio", "fiscal", "municipal", "mercado"}
BENEFITS = {"isenção", "desconto"}
STATUSES = {"anunciado"}


def _load_check_skills():
    spec = importlib.util.spec_from_file_location("check_skills", Path(__file__).resolve().parent / "check-skills.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def is_https(url):
    raw = str(url or "")
    try:
        u = urllib.parse.urlsplit(raw)
    except ValueError:
        return False
    return u.scheme == "https" and bool(u.netloc) and not any(c.isspace() for c in raw)


def date(value):
    if not value:
        return None
    parsed = dt.date.fromisoformat(value)
    # The site formats the string itself, so "20261231" and week dates are not accepted.
    if parsed.isoformat() != value:
        raise ValueError(f"'{value}' is not YYYY-MM-DD")
    return parsed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default="knowledge/incentives.json")
    ap.add_argument("--max-age", type=int, default=180)
    ap.add_argument("--today", default=dt.date.today().isoformat())
    args = ap.parse_args()
    today = date(args.today)

    data = json.load(open(args.file, encoding="utf-8"))
    if data.get("schema") != 2:
        print(f"{args.file}: 'schema' must be 2")
        return 1
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        print(f"{args.file}: 'entries' must be a non-empty list")
        return 1

    cs = _load_check_skills()
    terms = cs.glossary_terms()
    errors, warnings, seen = [], [], set()
    for i, e in enumerate(entries):
        eid = e.get("id") or f"#{i}"
        err = lambda msg: errors.append(f"{eid}: {msg}")
        if not e.get("id"):
            err("missing id")
        elif eid in seen:
            err("repeated id")
        seen.add(eid)
        kind = e.get("kind")
        if kind not in KINDS:
            err(f"kind '{kind}' not in {sorted(KINDS)}")
        text = e.get("text") or {}
        if not (isinstance(text, dict) and all(isinstance(text.get(k), str) and text[k] for k in ("pt", "en"))):
            err("text needs pt and en")
        else:
            clean = cs.STRIP_RE.sub(" ", text["pt"])
            for use, avoid, rx in terms:
                if rx.search(clean):
                    err(f"'{avoid}' in text.pt (glossary: use '{use}')")
        # The facts reach the same assistants as the skills (ohmigo's
        # energy_ev_rules_portugal, the plugin): every string in the entry passes the
        # same text-safety rules as SKILL.md.
        for problem in sorted(set(cs.text_problems(json.dumps(e, ensure_ascii=False)))):
            err(problem)
        src = e.get("source") or {}
        if not is_https(src.get("url")):
            err("source.url missing or not https")
        if not (isinstance(src.get("name"), str) and src["name"]):
            err("source.name missing")
        if isinstance(e.get("official"), dict) and not isinstance(e["official"].get("name", ""), str):
            err("official.name must be a string")
        try:
            checked = date(e.get("checkedAt"))
            vfrom, vto = date(e.get("validFrom")), date(e.get("validTo"))
        except (TypeError, ValueError) as ex:
            err(f"bad date: {ex}")
            continue
        if not checked:
            err("checkedAt missing")
            continue
        if checked > today:
            err(f"checkedAt {checked} is in the future")
        if vfrom and vto and vto < vfrom:
            err(f"validTo {vto} before validFrom {vfrom}")
        if str(e.get("series", "")).startswith("fundo-ambiental") or eid.startswith("fa-"):
            if not e.get("series") or not e.get("edition"):
                err("Fundo Ambiental entry needs series and edition")
        if kind == "municipal":
            if not e.get("municipality"):
                err("municipal entry needs municipality")
            if e.get("benefit") not in BENEFITS:
                err(f"benefit must be one of {sorted(BENEFITS)}")
            if not is_https((e.get("official") or {}).get("url")):
                err("municipal entry needs an https official.url")
        elif e.get("official"):
            official = e["official"]
            if not is_https(official.get("url") if isinstance(official, dict) else official):
                err("official.url not https")
        status = e.get("status")
        if status is not None and status not in STATUSES:
            err(f"status '{status}' not in {sorted(STATUSES)}")
        if status == "anunciado" and vfrom and vfrom <= today:
            err(f"announced entry with validFrom {vfrom} not in the future: open it or fix the date")
        in_force = status == "anunciado" or not vto or vto >= today
        if in_force and (today - checked).days > args.max_age:
            warnings.append(f"{eid}: {'announced' if status == 'anunciado' else 'in force'}, checkedAt {checked} older than {args.max_age} days")

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"{args.file}: {e}")
    if errors:
        return 1
    closed = sum(1 for e in entries if e.get("validTo") and date(e["validTo"]) < today)
    announced = sum(1 for e in entries if e.get("status") == "anunciado")
    in_force = len(entries) - closed - announced
    print(f"Knowledge: {len(entries)} entries valid ({closed} closed, {announced} announced, {in_force} in force)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
