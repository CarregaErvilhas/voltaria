#!/bin/sh
# Fails if a skill has no sources, no legislation, or no standard where its area needs one.
# Usage:
#   scripts/check-sources.sh              structural check (fast, offline)
#   scripts/check-sources.sh --check-links  also requests every https link (best effort)
#
# Every skills/<area>/<name>/SKILL.md must have a "## Fontes" section with:
#   - at least one https link,
#   - at least one link to Portuguese or EU legislation,
#   - at least one link to a standards body (ISO, IEC, CEN-CENELEC, IPQ, UNECE, OCA, EVRoaming, DATEX II),
#     in the areas with "standards": true in areas.json.
set -eu

check_links=0
[ "${1:-}" = "--check-links" ] && check_links=1

legislation='data\.dre\.pt|diariodarepublica\.pt|eur-lex\.europa\.eu'
standards='iso\.org|webstore\.iec\.ch|unece\.org|openchargealliance\.org|evroaming\.org|datex2\.eu|genorma\.com|cencenelec\.eu|ipq\.pt'
needs_standard=$(python3 -c 'import json; print(" ".join(a["id"] for a in json.load(open("areas.json", encoding="utf-8"))["areas"] if a["standards"]))')

bad=0
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT

for f in skills/*/*/SKILL.md; do
  # Only the text after the last "## Fontes" heading counts.
  if ! grep -q '^## Fontes' "$f"; then
    echo "$f: missing '## Fontes' section"
    bad=1
    continue
  fi
  sed -n '/^## Fontes/,$p' "$f" > "$tmp"

  if ! grep -q 'https://' "$tmp"; then
    echo "$f: '## Fontes' has no https link"
    bad=1
  fi
  if ! grep -Eq "$legislation" "$tmp"; then
    echo "$f: '## Fontes' has no link to legislation (DRE, Diário da República or EUR-Lex)"
    bad=1
  fi
  area=$(basename "$(dirname "$(dirname "$f")")")
  case " $needs_standard " in
    *" $area "*)
      if ! grep -Eq "$standards" "$tmp"; then
        echo "$f: '## Fontes' has no link to a standard (ISO, IEC, CEN-CENELEC, IPQ, UNECE, OCA, EVRoaming, DATEX II)"
        bad=1
      fi ;;
  esac
  # ELI type codes on data.dre.pt are short (dec-lei, port, lei); the long names
  # redirect to diariodarepublica.pt/dr/error with a 200, so a link check misses them.
  if grep -Eq 'data\.dre\.pt/eli/(decreto-lei|portaria|regulamento|despacho)/' "$f"; then
    grep -En 'data\.dre\.pt/eli/(decreto-lei|portaria|regulamento|despacho)/' "$f" |
      sed "s|^|$f: wrong ELI type (use dec-lei, port, or a /dr/detalhe/ link): line |"
    bad=1
  fi
done

if [ "$check_links" = 1 ]; then
  for f in skills/*/*/SKILL.md; do
    sed -n '/^## Fontes/,$p' "$f" | grep -Eo 'https://[^ )>,"]+' | sed 's/[.;,`]$//' | sort -u > "$tmp"
    while read -r url; do
      res=$(curl -s -o /dev/null -w '%{http_code} %{url_effective}' -L --max-time 30 -A 'Mozilla/5.0' "$url" || true)
      code=${res%% *}
      [ -n "$code" ] || code=000
      case "$res" in
        # The Diário da República answers 200 on its error page.
        *diariodarepublica.pt/dr/error*) echo "$f: DR error page $url"; bad=1; continue ;;
      esac
      if [ "$code" = 000 ]; then
        # Heavy endpoints (the MOBI.E NAP dumps) take minutes to send in full,
        # and the NAP answers 500 to a range request: ask for the headers only.
        code=$(curl -s -o /dev/null -w '%{http_code}' -L -I --max-time 90 -A 'Mozilla/5.0' "$url" || true)
        [ -n "$code" ] || code=000
      fi
      # A server error counts only if it is still there a moment later.
      case "$code" in
        5*)
          sleep 15
          code=$(curl -s -o /dev/null -w '%{http_code}' -L --max-time 30 -A 'Mozilla/5.0' "$url" || true)
          [ -n "$code" ] || code=000 ;;
      esac
      case "$code" in
        # 202/403/405: EUR-Lex, ISO and UNECE reject curl's user agent; the page exists.
        2*|3*|403|405) ;;
        # No answer, or a server error twice in a row: some Portuguese public sites (ENSE)
        # drop connections from cloud runners, and the MOBI.E NAP API answers
        # 500 to runners now and then. A moved or deleted page answers
        # 404/410, so these are reported but do not fail the check.
        000|5*) echo "::warning::$f: $code from $url" ;;
        *) echo "$f: $code $url"; bad=1 ;;
      esac
    done < "$tmp"
  done
fi

if [ "$bad" = 0 ]; then
  echo "Fontes: every skill has sources, legislation and, where its area needs them, standards links"
else
  exit 1
fi
