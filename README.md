# competitions

The entry registry for the WyattAu competition estate: every ladder, judge,
engine rating list, and tournament the estate competes in — one CSV source of
truth, validated in CI.

Chess engine entries (`latent-oracle`) are first-class: the chess circuit has
its own category and carries the current priority-1 actions.

## Layout

```
data/competitions.csv   # source of truth — one row per competition
docs/TRACKER.md         # rich notes: dated scrape (2026-10-30), dead-list, attack plan
scripts/check.py        # schema validator (stdlib only)
.github/workflows/ci.yml
```

## Schema

| column    | values |
|-----------|--------|
| `slug`    | kebab-case, unique |
| `name`    | display name |
| `url`     | official site (empty allowed only for `status=dormant`) |
| `category`| `chess` `bot-game` `rl-sim` `algo` `golf` `ctf` `quant` `data` `science` `robotics` `hub` `dormant` |
| `identity`| `handle` (pseudonym OK) · `kyc` (real name / institutional) |
| `cadence` | free text: continuous / 24/7 / annual / seasonal / event |
| `status`  | `todo` · `active` (open now) · `joined` · `dormant` (do not chase) |
| `priority`| `p1` (this week) · `p2` (this quarter) · `p3` (backlog) · empty for dormant |

## Usage

```sh
python3 scripts/check.py   # run locally; CI runs the same gate
```

## Now / next (as of 2026-10-30)

- **Live now**: TCEC Season 29 · ARC White-Box Estimation 2026 ($150k+, AIcrowd) · Battlesnake arena
- **Oct 31**: CodeCup 2027 test round opens
- **This week**: UCI-wrap `latent-oracle` → lichess-bot bridge → CCRL / CEGT / IPON submissions (three permanent public Elo baselines)
- **April**: IMC Prosperity · **July**: ICFP Contest · **December**: NeurIPS competition track workshop

Full dated plan: `docs/TRACKER.md` (Part H).

## Dogfood roadmap

Deliberately stdlib-only today. As it grows a tool surface, compose estate crates:

| need | estate crate |
|------|--------------|
| link-liveness crawler + status snapshots | `crawlkit` (pattern donor: `trendkit`) |
| HTTP checks with retry/budget | `fetchkit` + `retry-backoff` + `ratelimit` |
| CLI config (which platforms to watch) | `envstack` + `validkit` |
| scheduled watcher service (jittered intervals, drain) | `worker-kit` + `graceful` |
| spreadsheet export of the ladder view | `sheet-core` + `sheet-xlsx` |
| the competitor itself | `latent-oracle` + `latent-oracle-data` |

CI adopts `WyattAu/engineering-standards` `python-kit.yml` (uv + ruff + pyright
+ pytest) once this grows beyond a single validation script.

## Related

- `WyattAu/latent-oracle` — searchless neural chess engine (the competitor)
- `WyattAu/engineering-standards` — shared CI / policies
- `estate.yml` (estate root) — registry of record; this repo is registered as `research / support`
