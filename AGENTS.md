# AGENTS.md

Guidance for AI coding agents working in this repository.

## What this is

Voltaria is a set of Agent Skills in pt-PT about electric mobility and energy in Portugal, written **for agents, never as pages for humans**. It is the single content source for two consumers, and it doesn't know about either of them:

- the **ohmigo MCP** (`CarregaErvilhas/ohmigo-mcp`), which serves both through one tool, `ev_rules_portugal`: `topic` alone returns a skill, `topic` + `query` the matching facts in `knowledge/` (the facts topic is the file name, e.g. `incentives`). ohmigo keeps to electric mobility: it serves the skills in its own list (`SERVED` in its `src/voltaria.js`), so a new one here only reaches it when added there. `OHMIGO_AREAS` in `scripts/build-site.py` follows that list;
- an **agent that rebuilds ocarroeletrico.com** from each Voltaria release. Its system prompt lives in the site's repo, not here.

Each consumer decides how to present the content and in which language. Decisions and the reasons for them are in `docs/decisoes.md`: read it before changing structure, licensing or how sources are handled. Open work is in `docs/plano.md`; remove an item once it is done. What nobody could verify (blocked sites, unread documents, our own readings of the law) is in `docs/por-verificar.md`, and sources that contradict each other are in `docs/contradicoes.md`: read both before settling a doubt in a skill, and take an item out in the PR that settles it.

The one page for people is the website in `site/` (https://voltaria.ocarroeletrico.com), which explains what Voltaria is and sends people to ohmigo. It never repeats what the skills say; `site/README.md` has how it's built.

**Semver:** updating facts or vehicle specifications is a patch, a new skill or area is a minor, and renaming a skill, changing the fact format or the folder layout is a major, because skill names are the `topic` values of `ev_rules_portugal` in ohmigo. Taking a skill out of a plugin edition, or changing which branch an edition lives on, is a major too: people who installed it lose something. Moving a skill to another area is a minor: consumers find it by name. A `vX.Y.Z` tag triggers `release.yml`, which publishes one zip per skill with the LICENSE and updates two branches that `scripts/build-plugin.py` builds from `plugin/`: `plugin`, with every skill, which `.claude-plugin/marketplace.json` points to, and `marketplace`, which Claude's plugin directory follows, without the skills in the script's `LEFT_OUT` (the directory can't review more than 500 KiB).

## Commands

Run from the repo root, with the `brand/` submodule checked out (`git submodule update --init`). The checks need only `sh` and `python3` (stdlib). CI runs the four content checks, the catalogue check and its tests, `evals/run.py check` and `build-site.py --check` in `checks.yml` on every PR and on `main`:

```sh
scripts/check-skills.py                  # layout, frontmatter, name = folder, "## Imagens", no prices, glossary "Evitar" terms
scripts/check-knowledge.py               # knowledge/incentives.json structure and dates
scripts/check-vehicles.py                # knowledge/vehicles/: fields, limits, sources per value
scripts/sync_ev_data.py render --check   # the catalogue in skills/veiculos/catalogo-ev/ matches knowledge/vehicles/
scripts/sync_ev_data.py fetch            # read the Dutch register again and rewrite the versions it owns (network, 1-2 min)
scripts/check-sources.sh                 # every skill's "## Fontes" has legislation, plus a standard where its area needs one
scripts/check-sources.sh --check-links   # also requests every URL (slow, network)
scripts/check-dco.sh origin/main..HEAD   # every commit signed off by its author (DCO), local check before a push
scripts/build-site.py --check            # the website: same keys in pt and en, none unused, glossary
scripts/build-site.py                    # build it into _site/ (pages.yml publishes it from main)
scripts/build-plugin.py 1.2.3 /tmp/p     # the Claude plugin folder, as the plugin branch gets it; --marketplace for the directory's (no web addresses: docs/decisoes.md)
scripts/check-directory.py listing.json  # does Claude's directory serve the head of the marketplace branch? (directory-check.yml, hourly; opens an issue)
python3 -B -m unittest discover -s tests # unit tests of the scripts
```

`check-knowledge.py --today YYYY-MM-DD --max-age DAYS` changes the reference date and the staleness window (default 180 days; stale entries only warn).

Evals (`evals/README.md` has the detail; anything except `check` costs money):

```sh
python3 evals/run.py check                           # validate questions.json against skills/, free
python3 evals/run.py run --smoke --profile fast      # quick dev smoke (small/low answer, mid/medium judge)
python3 evals/run.py run --smoke --dry-run           # cost estimate only (default decision profile)
python3 evals/run.py run --skill sub-cpe             # one skill's questions, without vs with skill
python3 evals/run.py run --ids sub-01,sub-04         # specific questions
python3 evals/run.py ablate --skill sub-cpe --cited-only
python3 evals/run.py run --backend mock --smoke      # pipeline test, no model calls
```

The default backend `cli` runs a nested `claude -p` (no tools, no MCP, no CLAUDE.md) in an empty folder, and needs `claude auth login`. Results are cached in `evals/.cache/`, so re-runs are free. Each command refuses to start above `budget_usd` in `evals/config.json` unless you pass `--budget`.

## How the pieces constrain each other

- **The area is a folder, the name is the identity.** A skill lives in `skills/<area>/<name>/`, and `areas.json` has the areas, their names in both languages and whether their skills must cite a standard. Names are unique across areas. What is published has no areas: `<name>.zip`, the plugin's `skills/<name>/` and ohmigo's topic. `skill_files()` in `check-skills.py` is the one place that knows the layout for the Python scripts; `check-sources.sh`, `release.yml` and `evals/run.py` have their own glob.
- **Each area's README draws its borders.** A concept is explained in one skill, and the others point to it by name. Read the README before adding a skill, and update it when a border moves.
- **Voltaria doesn't choose what each site publishes.** A site lists the skills it wants in its own repo, so a new skill here never breaks one. Don't add audience or site flags to the skills.
- **`glossario.md` is enforced.** `check-skills.py` parses its table, and any term in the "Evitar" column (split by `;`) fails every skill that uses it. URLs, `code` spans and the `## Fontes` section are exempt. Adding an "Evitar" term can break skills that already exist: run the check.
- **The website also reads `brand/`**, a submodule of `CarregaErvilhas/Brand` pinned to a release tag (Dependabot bumps it). The group page's list comes from its `group.json`, and the build copies its mascots and fonts; `site/README.md` has the detail. Never edit `brand/` here: fix it in Brand, by PR. Nothing the skills' consumers read is in it.
- **The website reads `skills/` and the glossary.** Its topic list and `llms.txt` come from the skill folders and their `description`, so a new or renamed skill shows up on the next deploy. The catalog filters are the areas of `areas.json` that have skills. Its Portuguese text (`site/strings.json`) must pass the same "Evitar" terms as the skills.
- **Section titles are an API.** Each eval question's `source` is `skill#Exact section title`, and ablation uses it. Renaming a `##`/`###` heading breaks `evals/run.py check` until `evals/questions.json` is updated.
- **Prices live outside the skills.** `check-skills.py` rejects € amounts in skill text. Prices come from ohmigo's tools; dated amounts (incentives, tax limits) go in `knowledge/incentives.json`. The evals inject those facts into `incentivos` and `empresas-e-frotas` (`facts_for_skills` in `evals/config.json`).

## Skill format

`skills/<area>/<name>/SKILL.md` (template: `docs/modelos/skill.md`), where `name` uses lowercase letters, digits and hyphens and equals the folder name. The frontmatter `description` must be double-quoted and at most 1024 characters (an unquoted `: ` breaks YAML). The existing skills share this shape:

- Opening line addressed to the assistant ("Escrito para ti, o assistente. Responde na língua do utilizador…"), then `## Regras` at the top.
- Topic sections, often ending with `## Confusões a corrigir`.
- `## Fontes` last, split into `### Legislação`, `### Normas e standards` and `### Outras fontes`. `check-sources.sh` requires a DRE/Diário da República or EUR-Lex link and, in the areas with `"standards": true`, a link to a standards body (ISO, IEC, CEN-CENELEC, IPQ, UNECE, OCA, EVRoaming, DATEX II, Genorma). For DR links use the ELI codes `dec-lei` and `port`. The long forms redirect to an error page that returns 200.
- Photos are links, never files: an optional `## Imagens` before `## Fontes`, each line `- [description](https://...). Author, licence.` The text must make sense without them, because many clients only show text.
- When something is covered better elsewhere, point to the other skill by name instead of duplicating it.
- No prices and no counts (stations, market shares, sales). Cite the article of the law, not a summary of it.

## Sources and content rules

- **Third-party text is a source, not text.** Rewrite in our own words. Copying requires written permission from the author, recorded in `docs/fontes/<author>.md` with what came from each page and where it went. The UVE has given permission, but we still rewrite, because it doesn't cover relicensing its text under CC-BY-4.0. The UVE manual is CC BY 4.0 and can be adapted, with credit.
- **Mark who is speaking.** A point taken from a third party carries an inline marker such as `[UVE, manual]`, `[DGEG, FAQ …]` or `[MOBI.E, …]`, so the agent presents it as that body's position rather than as law. Ministers' statements reported in the press are `[imprensa]` and are never a rule. What a professional knows from the job, with no law or standard behind it, is `[prática, instalador]` (or whoever says it).
- **No brands, shops or installers recommended, and no affiliate links.** Contributors may sell what they write about: CONTRIBUTING.md asks them to say so.
- **Incentives are official sources only** (Fundo Ambiental, AT, Diário da República, the Government's site, IFAP, or whichever public body runs the support). The only exception is `kind: "municipal"` entries: their `source` is the UVE parking list, and the town hall's link goes in `official`.
- **`knowledge/incentives.json`** (`schema: 2`). Every entry has `id`, `kind` (`apoio`/`fiscal`/`municipal`/`mercado`), `text.pt` + `text.en`, an https `source{url,name}`, `checkedAt`, and `validFrom`/`validTo`.
- Fundo Ambiental entries also need `series` + `edition`.
- Closed entries stay as history and are never presented as open.
- `status: "anunciado"` marks a support the government announced that has no notice yet. It doesn't count as in force, and any `validFrom` it has must be in the future.
- Bump `checkedAt` only when the source was actually re-read.
- **`knowledge/vehicles/<brand>/<model>.json`** (`schema: 1`) has the specifications of each vehicle, and `fields.json` next to it lists every field allowed, with type, unit, limits and labels. Every value has a source with a market and a date, and a missing value stays missing: never fill one from memory. ev-database and evkx are blocked in `check-vehicles.py` until there is written permission (`docs/fontes/bases-de-veiculos.md`). `scripts/sync_ev_data.py` owns the versions whose sources include `rdw`: don't edit them by hand, the next sync overwrites them. Battery and charging for those go in `scripts/ev_data/supplement.json`, a new model or alias in `scripts/ev_data/models.json`, and a version for the Portuguese market is written by hand in the model's file, where the sync leaves it alone.
- **`skills/veiculos/catalogo-ev/index.md` and `marcas/`** are generated from that folder, so the zip and the full plugin carry the data (it doesn't fit in the marketplace edition). After any change in `knowledge/vehicles/`, run `scripts/sync_ev_data.py render`.

## Workflow

- Licence: content (skills, `knowledge/`, `glossario.md`, other text) is CC-BY-4.0; code (`scripts/`, `evals/`, `.github/`, the site's HTML, CSS and JS) is MIT. The brand is outside both: the Voltaria name, its mascot, icon and the images made from them aren't licensed (README, "O nome e a imagem ficam de fora"), and ohmigo's mascot on the site is ohmigo's. The Nunito font keeps its own licence (SIL OFL 1.1, next to the font file).
- Every commit needs `git commit -s`. `dco.yml` rejects PRs with commits that aren't signed off. It and the `indexnow` job in `pages.yml` call shared workflows in CarregaErvilhas/.github, so the group keeps one copy of each.
- Everything goes in by PR, reviewed by CODEOWNERS. Only squash and rebase merges are allowed.
- Several sessions often work on this repo in parallel. Rebase on `main` before pushing, and expect conflicts in the shared files (`glossario.md`, `docs/plano.md`, `evals/questions.json`).
