# ShopBrain

A vertical AI agent for cold heading shop floors. Built on the Jern Yao
JBF-30B4SUL 4-station bolt former (Mimir Metals machine MM-14).

One model, a set of trustworthy tools, and a safety gate it cannot bypass.
The LLM never does math, never invents a dimension, and never writes an
unsafe setup — those are enforced in deterministic Python, not by asking
the model nicely.

Mimir Logic LLC · Warren, MI

---

## What it does

- **Blueprints** — verified dimensions, tolerances, and station progression
  for all six weld stud families, extracted once from the prints and stored
  as auditable tables (no live OCR at query time).
- **Tooling** — full die/punch/pin/spacer/KO lists per family, plus a
  changeover staging list.
- **Math** — piece weight, blank-length estimation, unit conversion. The
  model picks the tool and the arguments; the arithmetic happens in code.
- **Setups** — recall and save machine setpoints. Every save runs the
  Safety Agent first; values past machine limits are blocked, not saved.
- **Quality** — measured-vs-tolerance inspection with near-limit warnings.
- **Troubleshooting** — Brankamp PROKOS X5 error code lookup; open-ended
  problems fall back to the LLM tier.

## Architecture

```
operator question
  └─> agent/loop.py        model picks tools
        └─> agent/tools.py executors run the work
              └─> orchestrator.py   <- safety veto lives HERE
                    └─> v3 agents -> SQLite
```

The safety gate is unreachable-around by design: `save_setup` *is* the
orchestrator call that runs the Safety Agent first. There is no other
write path.

## Layout

```
shopbrain/
├── agents/            specialist agents (setup, quality, troubleshoot, safety)
├── data/              machine specs, Brankamp errors, database, db tuning
├── orchestrator.py    deterministic router + safety veto
├── config.py          all settings, env-overridable
├── logging_setup.py   rotating file logs
└── agent/
    ├── loop.py        agent loop + Anthropic/Gemini/Mock adapters
    ├── tools.py       the tool registry
    └── data/          verified blueprints + tooling
tests/                 orchestrator contract tests
evals/                 operator-phrasing -> expected-tool eval set
run_simulation.py      scripted simulated shift
backup_db.py           nightly timestamped SQLite backup
check.py               one-command health check
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env        # then add your API key to .env
```

Set your model provider and key in `.env`:

```
SB_MODEL_PROVIDER=gemini
GEMINI_API_KEY=your-key-here
```

## Running

```bash
python check.py                                    # all checks — run before every commit
python evals/run_evals.py --provider gemini        # the real eval (needs API key)
python run_simulation.py                           # simulated shift
pytest tests/ -v                                   # contract tests
python backup_db.py                                # back up the database
```

`python check.py` green = safe to commit, push, or demo.

## House rules

- No new write paths. Everything that changes state goes through the orchestrator.
- Don't "fix" a failing eval by weakening the eval. Fix the agent.
- Blueprint and tolerance data comes from the verified tables only.
- Commit after every working change, with a message saying what it does.
- Run `check.py` before every commit and after every AI coding session.

## Status

Phase 1 complete: tool-calling agent, safety gate verified, mock evals
passing. Next: real-provider evals, then FastAPI endpoint and Cloud Run
deploy (Phase 2 in CLAUDE.md).

---

Private repository. Owned IP, Mimir Logic LLC.
