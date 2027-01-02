#!/usr/bin/env python3
"""Build per-app voltaria-bundle-v1.json.gz files for the Android apps.

Standard library only. Deterministic: same Voltaria commit/tag, same bytes.

Usage:
  scripts/build-app-bundles.py --out _site              # write _site/<app>/voltaria-bundle-v1.json.gz
  scripts/build-app-bundles.py --latest-tag --out _site # build from the highest semver vX.Y.Z tag
  scripts/build-app-bundles.py --flat --out dist        # write dist/<app>-voltaria-bundle-v1.json.gz
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = 1
FILENAME = "voltaria-bundle-v1.json.gz"
MAX_GZIP_BYTES = 2 * 1024 * 1024
MAX_RAW_BYTES = 16 * 1024 * 1024
SEMVER_TAG_RE = re.compile(r"^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")

# Must stay in sync with Android/scripts/build-voltaria-bundle.py, OCarroEletrico/scripts/oce.py
# and Renovaveis/scripts/core.py.
CARRO_GROUPS = [
    ("casa", ["carregar-em-casa", "instalacao-eletrica", "sub-cpe"]),
    ("rua", ["carregamento-publico"]),
    ("carro", ["baterias", "autonomia", "catalogo-ev"]),
    ("dinheiro", ["incentivos", "empresas-e-frotas"]),
    ("pro", ["afir", "afir-nap", "tarifas-de-acesso", "tecnologia-de-carregamento"]),
    ("ponte", ["paineis-solares", "instalar-paineis", "bateria-em-casa", "tarifas-de-eletricidade"]),
]

RENOVAVEIS_GROUPS = [
    ("casa", ["paineis-solares", "instalar-paineis", "licenciamento-de-paineis", "bateria-em-casa", "eolica-em-casa"]),
    ("calor", ["aquecer-a-casa", "bombas-de-calor", "piso-radiante"]),
    ("tarifas", ["incentivos", "tarifas-de-eletricidade", "tarifas-de-gas"]),
    ("partilha", ["autoconsumo-coletivo", "garantias-de-origem"]),
    ("agua", ["mini-hidrica", "geotermia", "bombagem-hidroeletrica"]),
    ("baterias", ["seguranca-de-baterias", "licenciamento-de-baterias", "bateria-na-empresa", "bateria-em-postos", "bateria-na-rede"]),
    ("centrais", ["centrais-solares", "parques-eolicos", "licenciamento-de-renovaveis", "metas-de-renovaveis"]),
]

APPS = {
    "carro": CARRO_GROUPS,
    "renovaveis": RENOVAVEIS_GROUPS,
}


def latest_semver_tag(repo: Path) -> str:
    """Return the highest vMAJOR.MINOR.PATCH tag in repo, or exit if none exist."""
    out = subprocess.run(
        ["git", "-C", str(repo), "tag", "--list", "v*.*.*"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    parsed = []
    for tag in out:
        m = SEMVER_TAG_RE.match(tag.strip())
        if m:
            parsed.append((tuple(int(g) for g in m.groups()), tag.strip()))
    if not parsed:
        raise SystemExit(f"no semver vX.Y.Z tags found in {repo}")
    parsed.sort()
    return parsed[-1][1]


def git_source_info(repo: Path, ref: str = "HEAD") -> dict[str, str]:
    def run(*args: str) -> str:
        return subprocess.run(
            ["git", "-C", str(repo), *args],
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()

    commit = run("rev-parse", f"{ref}^{{commit}}")
    date = run("log", "-1", "--format=%cs", commit)
    return {"commit": commit, "date": date}


def extract_ref(repo: Path, ref: str, dest: Path) -> None:
    """Extract only the skills/ and knowledge/ trees of ref into dest, refusing symlinks."""
    proc = subprocess.run(
        ["git", "-C", str(repo), "archive", "--format=tar", ref, "skills", "knowledge"],
        check=True,
        capture_output=True,
    )
    resolved_dest = dest.resolve()
    with tarfile.open(fileobj=io.BytesIO(proc.stdout), mode="r:") as tf:
        for member in tf.getmembers():
            if member.issym() or member.islnk():
                raise SystemExit(f"ref {ref} contains symlink/hardlink {member.name!r}")
            target = (dest / member.name).resolve()
            try:
                target.relative_to(resolved_dest)
            except ValueError as exc:
                raise SystemExit(f"tar entry escapes destination: {member.name!r}") from exc
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
            elif member.isfile():
                target.parent.mkdir(parents=True, exist_ok=True)
                src = tf.extractfile(member)
                if src is not None:
                    target.write_bytes(src.read())


def check_within(path: Path, root: Path) -> Path:
    resolved_root = root.resolve()
    resolved = path.resolve()
    try:
        resolved.relative_to(resolved_root)
    except ValueError as exc:
        raise SystemExit(f"path escapes Voltaria tree: {path} -> {resolved}") from exc
    return resolved


def frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("frontmatter must start on line 1")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("frontmatter has no closing ---")
    fields: dict[str, str] = {}
    for line in text[4:end].split("\n"):
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"bad frontmatter line: {line!r}")
        value = value.strip()
        if value.startswith('"') and value.endswith('"') and len(value) >= 2:
            value = value[1:-1].replace('\\"', '"')
        fields[key.strip()] = value
    return fields, text[end + 5:]


def skill_files(skill_dir: Path, tree: Path) -> list[dict[str, str]]:
    extras = []
    for path in sorted(skill_dir.rglob("*.md")):
        if path.name == "SKILL.md":
            continue
        check_within(path, tree)
        rel = path.relative_to(skill_dir).as_posix()
        extras.append({"path": rel, "text": path.read_text(encoding="utf-8")})
    return extras


def read_skills(tree: Path, groups: list[tuple[str, list[str]]]) -> list[dict]:
    paths: dict[str, Path] = {}
    for p in sorted((tree / "skills").glob("**/SKILL.md")):
        check_within(p, tree)
        name = p.parent.name
        if name in paths:
            raise SystemExit(f"two skills named {name!r}")
        paths[name] = p
    skills = []
    for gid, slugs in groups:
        for slug in slugs:
            path = paths.get(slug)
            if path is None:
                raise SystemExit(f"skill {slug!r} not found under {tree / 'skills'}")
            raw = path.read_text(encoding="utf-8")
            fields, body = frontmatter(raw)
            title = next((line[2:].strip() for line in body.split("\n") if line.startswith("# ")), slug)
            area = path.parent.parent.name if path.parent.parent.name != "skills" else ""
            entry: dict = {
                "name": fields.get("name", slug),
                "slug": slug,
                "group": gid,
                "area": area,
                "title": title,
                "description": fields.get("description", ""),
                "body": body.strip() + "\n",
                "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
            }
            extras = skill_files(path.parent, tree)
            if extras:
                entry["files"] = extras
            skills.append(entry)
    return skills


def read_incentives(tree: Path) -> dict:
    inc_path = check_within(tree / "knowledge" / "incentives.json", tree)
    data = json.loads(inc_path.read_text(encoding="utf-8"))
    if "entries" not in data or not isinstance(data["entries"], list) or not data["entries"]:
        raise SystemExit("incentives.json has no entries")
    return {"schema": data.get("schema", 1), "entries": data["entries"]}


def read_vehicles(tree: Path) -> dict:
    root = check_within(tree / "knowledge" / "vehicles", tree)
    fields = json.loads(check_within(root / "fields.json", tree).read_text(encoding="utf-8"))
    models = []
    for path in sorted(root.glob("*/*.json")):
        check_within(path, tree)
        data = json.loads(path.read_text(encoding="utf-8"))
        if "brand" not in data or "model" not in data or "versions" not in data:
            raise SystemExit(f"unexpected vehicle file {path}")
        models.append(data)
    return {"fields": fields, "models": models}


def build_bundle(tree: Path, app: str, source: dict[str, str]) -> dict:
    groups = APPS[app]
    bundle: dict = {
        "schema": SCHEMA,
        "app": app,
        "source": source,
        "groups": [{"id": gid, "skills": slugs} for gid, slugs in groups],
        "skills": read_skills(tree, groups),
        "incentives": read_incentives(tree),
    }
    if app == "carro":
        bundle["vehicles"] = read_vehicles(tree)
    return bundle


def encode_bundle(bundle: dict) -> tuple[bytes, int]:
    raw = json.dumps(bundle, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(raw) > MAX_RAW_BYTES:
        raise SystemExit(f"bundle raw size {len(raw)} exceeds {MAX_RAW_BYTES} bytes")
    buf = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", compresslevel=9, fileobj=buf, mtime=0) as gz:
        gz.write(raw)
    gz_bytes = buf.getvalue()
    if len(gz_bytes) > MAX_GZIP_BYTES:
        raise SystemExit(f"bundle gzip size {len(gz_bytes)} exceeds {MAX_GZIP_BYTES} bytes")
    return gz_bytes, len(raw)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True, help="output directory")
    ap.add_argument("--only", choices=sorted(APPS), help="build only one app")
    ap.add_argument("--flat", action="store_true", help="write <app>-voltaria-bundle-v1.json.gz instead of <app>/voltaria-bundle-v1.json.gz")
    ref_group = ap.add_mutually_exclusive_group()
    ref_group.add_argument("--ref", help="git ref/tag to build from (extracts via git archive)")
    ref_group.add_argument("--latest-tag", action="store_true", help="build from the highest semver vX.Y.Z tag")
    args = ap.parse_args(argv)

    out_dir = Path(args.out).resolve()
    apps = [args.only] if args.only else ["carro", "renovaveis"]

    ref = latest_semver_tag(ROOT) if args.latest_tag else args.ref
    if ref:
        source = git_source_info(ROOT, ref)
        with tempfile.TemporaryDirectory() as tmp:
            tree = Path(tmp)
            extract_ref(ROOT, ref, tree)
            for app in apps:
                _write_one(tree, app, source, out_dir, args.flat, label=ref)
    else:
        source = git_source_info(ROOT, "HEAD")
        for app in apps:
            _write_one(ROOT, app, source, out_dir, args.flat, label="HEAD")
    return 0


def _write_one(tree: Path, app: str, source: dict[str, str], out_dir: Path, flat: bool, label: str) -> None:
    bundle = build_bundle(tree, app, source)
    data, raw_len = encode_bundle(bundle)
    dest = out_dir / (f"{app}-{FILENAME}" if flat else f"{app}/{FILENAME}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"wrote {dest}: app={app} ref={label} ({len(bundle['skills'])} guides, {raw_len // 1024} KiB raw, {len(data) // 1024} KiB gz)")


if __name__ == "__main__":
    sys.exit(main())
