# Learning Artifact

[![skills.sh](https://skills.sh/b/jjjardev/learning-artifact)](https://skills.sh/jjjardev/learning-artifact)

Learning Artifact is a standalone Agent Skill that diagnoses what a learner actually knows, teaches only the gaps one session at a time, confirms mastery after a delay, reviews gaps on a per-gap schedule with explicit due dates, then tests with novel problems and a structured explanation. It is deliberately strict: same-day success is provisional, and the word "mastered" is earned at the *next* session, not the same one.

Built for opencode and pi first. Works in any host that implements the [Agent Skills specification](https://agentskills.io/specification). No dependencies.

## How a session works (v3)

1. **Diagnose (≤20 questions).** Four goal/constraint items (persisted), then 12–18 adaptive two-tier items (answer + reason + confidence) plus a few generation probes. No expert defaults. A lucky guess never waives a prerequisite: diagnosis-only knowledge stays `provisional/inferred` until spot-checked.
2. **Teach one gap per session** (~45 min default, your stated minutes): delayed recall of last session's gap → due review (max 3) → attempt → short lesson → faded practice → free recall → production/experiment → teach-back gate (parked after 2 failed cycles, never an infinite loop).
3. **Confirm later.** Teach-back pass = `provisional`. Next session's closed-book delayed recall = `mastered`. Review grades (0–3) grow/shrink each gap's interval `S`; a miss on a mature gap shrinks it (`×0.2`) instead of resetting it to 1 day.
4. **Test.** Blueprint key written *before* answers are read; ≥1 unseen task per core gap; structured explanation (250–400 words or segmented teach-back, assembled from your own teach-backs — no cold 800-word essay). Pass is compensatory with critical floors (Accuracy and Reasoning ≥ 7, mean ≥ 7, nothing scored below 5), provisional same-day and confirmed by a short unseen probe at +7 days. Retests are targeted at failed gaps only.

Experiments are evidence, on a ladder: a correct output alone proves nothing (L1); a correct prediction before running is weak (L2); you changing one variable correctly, or breaking and fixing it (L3), can move a gap to provisional; explaining an anomaly (L4) is mastery-grade. Works for non-coding topics (compare-two-drafts, counterexample hunts, predict-then-simulate) and in plain chat.

## What's new in v3

- One-gap, time-boxed sessions instead of unbounded 3–5-lesson sittings; first teaching payoff by question ~20, not 65.
- Delayed confirmation before "mastered" — the core fix: same-day performance no longer masquerades as learning.
- Scheduler repaired: explicit `next_due` dates, four recall grades, bounded growth, post-lapse stability that keeps history, due-only serving with a backlog pause, and graduation (mastered gaps archive instead of clogging review forever). The old `D` parameter, which never actually affected scheduling, is gone.
- Probes never happen during measurement — they come after a frozen verdict, max 2, logged verbatim. (v2 contradicted its own rule here; v3 doesn't.)
- STATE v3: ISO date (no more "how many days passed?" per gap), persisted constraints, an invariant checksum line — a corrupted paste-back is flagged `STATE UNCERTAIN` instead of silently taught from.
- One topic per folder: `learning-space/<topic-slug>/…`, with `gap-map.md` canonical and `STATE.md` generated from it.
- Single source of truth: `prompts/learning-artifact.md` is **generated** from `SKILL.md` by `scripts/build_prompt.py` (`--check` fails if they drift). Never edit the prompt copy by hand.
- Honest plain-chat parity: without files you lose the anti-scroll answer files and file-cited experiment evidence (assistance is declared, honor-based in both modes). The skill no longer claims otherwise.

## Artifacts (harness mode)

```text
learning-space/
└── <topic-slug>/
    ├── STATE.md      generated from gap-map.md, rewritten at session end
    ├── gap-map.md    canonical ordered gap list with S / next_due / lapses
    ├── log.md        append-only: verdicts, scores, misconceptions, metrics
    ├── answers/      session-NN.md (+ retry suffixes), test.md drafts
    ├── experiments/  <gap-id>-<slug>.md evidence files
    └── reports/      <topic>-report-<YYYY-MM-DD>.md (full or session report)
```

Plain-chat mode: the printed `LEARNER STATE` block is the resume payload. Save it as `learning-<topic>-state.txt`.

### Resume addendum (plain chat, fresh chat)

Paste your saved STATE block, then today's date:

```text
=== learning-artifact STATE v3 ===
<your saved block>
today: <YYYY-MM-DD>
continue
```

If you didn't save the block: paste whatever STATE you have — the skill will flag mismatches instead of inventing missing gaps or dates.

## Install

The skills CLI requires Node.js 22.20 or later. Install it globally:

```bash
npx skills add jjjardev/learning-artifact -g
```

Manual install for opencode or pi:

```bash
mkdir -p .agents/skills
git clone https://github.com/jjjardev/learning-artifact /tmp/learning-artifact
cp -R /tmp/learning-artifact/.agents/skills/learning-artifact .agents/skills/
# plain-chat prompt (regenerate after any SKILL.md edit):
python3 /tmp/learning-artifact/scripts/build_prompt.py --check
```

Both opencode and pi discover project skills under `.agents/skills/`.

## Use

Give the skill a learning goal:

```text
Teach me Bayesian inference for product analytics.
```

Or invoke it directly:

```text
/skill:learning-artifact
```

In harness mode each session's questions land in `answers/session-NN.md`, filled in from memory and checked from the file; failed checks produce a follow-up file (`session-01b.md`), never an overwrite. Resume by pointing at the topic folder, or pasting STATE + today's date in a fresh chat.

## Plain-chat prompt

For a chat interface without skill support, paste [`prompts/learning-artifact.md`](prompts/learning-artifact.md) as your first message and end it with `SEED: <goal>`. Regenerate it after editing the skill: `python3 scripts/build_prompt.py`.

## Repository layout

```text
.agents/skills/learning-artifact/SKILL.md   the Agent Skill (canonical source)
prompts/learning-artifact.md                plain-chat prompt (GENERATED — do not edit)
scripts/build_prompt.py                     prompt generator + drift check (--check)
tests/fake-learners.md                      manual regression pack (3 scripted learners)
README.md                                   this file
```

After any `SKILL.md` edit: run `python3 scripts/build_prompt.py`, then work through `tests/fake-learners.md`.

## Compatibility

- opencode: loads the skill from `.agents/skills/` or through the `skill` tool.
- pi: loads the skill from `.agents/skills/` or by `/skill:learning-artifact`.
- Other Agent Skills hosts: install under their standard skills directory.

## License

MIT
