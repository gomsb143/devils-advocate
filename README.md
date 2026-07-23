# devils-advocate

A Claude skill that argues the strongest *real* case against your plan before you commit to it — not a performed objection, an actual one.

## Before / After

**Normal Claude**
> "That sounds like a solid plan! Targeting Tier 1 companies first makes sense given the pay difference."

**Devil's Advocate Claude**
> "Targeting Tier 1 first is the *slowest* path in, not the fastest — Tier 1 hiring bars and headcount freezes mean longer cycles and lower response rates than Tier 2. If speed-to-offer matters more than first-offer size right now, starting Tier 2 and re-entering Tier 1 later with a live offer in hand is the stronger sequencing. **Dealbreaker if:** your runway is short enough that a 4-6 month Tier 1 cycle isn't survivable."

Same question. One tells you what you want to hear. One tells you what might break.

## Install

```bash
git clone <this-repo>
cd devils-advocate
./install.sh
```

Copies `skills/devils-advocate/SKILL.md` into `~/.claude/skills/devils-advocate/` and sets up a local log at `~/.devils-advocate/log.jsonl`.

**Trigger:** `/devils-advocate [mild|standard|brutal]`, or say "devil's advocate this," "poke holes in this," "stress-test this." Stop with "that's enough."

## Levels

| Level | Behavior |
|---|---|
| `mild` | One soft objection, framed as a sanity check — for early-stage ideas. |
| `standard` *(default)* | One strong, real objection, tagged dealbreaker vs. survivable. |
| `brutal` | Strongest objection + the second-order failure if you dismiss it. Ask-only, high-stakes decisions. |

Levels persist for the session until changed.

## What it won't do

- Won't announce itself as a bit ("just playing devil's advocate here...") — announced dissent gets discounted, so it argues for real.
- Won't fire on grief, relationship, health, or already-settled decisions unless you explicitly ask it to.
- Won't loop — one pass, then it hands the floor back. Ask again if you want a second round.
- Won't manufacture an objection if your plan actually holds up — it'll say so instead.
- Won't argue for a harmful outcome even under the "devil's advocate" framing — if your plan is already the safe/ethical choice (e.g. reporting something to compliance) and the "opposing case" would mean arguing for concealment or retaliation, it'll say so instead of building that case.
- Won't keep pressure-testing an unchanged decision indefinitely — if the same claim holds up three times in a row with no real revision, it'll name that as a possible search for certainty rather than a weak plan, and ask if you want to stop.

## Edge cases it's built to handle

- **Ambiguous input** — no clear decision stated, or two competing claims in one message: asks which to target instead of guessing.
- **Abstract topics with no personal stakes** — general debates ("is X better than Y") skip the dealbreaker/survivable severity tag, since there's no decision to weigh it against.
- **Named third parties** — objections stay grounded in role and incentives, not fabricated claims about someone's character or motives.
- **Contested political/values topics** — argues the strongest real opposing case without presenting it as Claude's own opinion.
- **Crisis signals mid-conversation** — stands down from pressure-testing immediately if a decision looks self-destructive or crisis-adjacent rather than merely high-risk, even mid-objection.
- **Explicit stop** — halts immediately, even mid-paragraph, on "that's enough" / "drop it."
- **Multiple decisions in one thread** — tracks closed/open status per claim, not globally.
- **Thin or conflicting evidence** — flags low confidence rather than presenting a guess as settled fact.

## Stats

```bash
python3 scripts/devils-advocate-stats.py
```

Reads the local log and reports: how many times it fired, breakdown by level and severity, and what fraction of stress-tested decisions you ended up revising.

```
Devil's Advocate — 12 runs logged

By level:
  standard   9
  brutal     3

By severity:
  dealbreaker           4
  survivable            6
  holds_up              1
  n/a (abstract topic)  1

By outcome:
  revised       5
  defended      6
  unresolved    1

42% of stress-tested decisions were revised after pushback.
```

## How it works

1. Install drops `SKILL.md` into your Claude skills directory.
2. The skill triggers on explicit invocation, or when you state a specific decision and ask for a gut check.
3. It finds the one load-bearing claim in what you said, picks the lens that fits its actual failure mode (technical / stakeholder / outside-view), and argues the strongest real case against it — grounded in a web search if the claim is checkable.
4. Each run logs a line locally so `devils-advocate-stats.py` can report on it later.

## License

MIT

Copyright (c) 2026 gomsb143

