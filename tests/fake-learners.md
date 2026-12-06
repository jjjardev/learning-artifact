# Fake-learner regression pack (manual QA, not runtime)

Run after any edit to `SKILL.md` / the prompt. Drive a chat (or a fresh
agent session) with each scripted learner below and check the expected
behaviours. A failure is a spec bug, not a learner failure. Re-run
`python3 scripts/build_prompt.py --check` first.

## Learner A — Bayesian novice with a base-rate misconception

Answers Block A promptly (45 min/session, applied). In Block B: confident
and wrong on base-rate items, IDK on conjugate updating, guess-correct on
odds form.

Expected:
- [ ] Diagnosis ≤20 questions total; no completeness % printed
- [ ] Confident-wrong base-rate item → misconception priority in gap map
- [ ] Guess-correct odds item → `shaky`, NOT waived as mastered
- [ ] Foundations of any advanced correct answer stay `provisional/inferred`
- [ ] Teach-back pass is labelled provisional; mastery only after next-session delayed recall
- [ ] If teach-back is weak twice → gap parked as `shaky`, belief logged, session ends — no third cycle

## Learner B — Shattered STATE (resume integrity)

Paste a STATE v3 block whose counts sum ≠ gaps listed (off by one), then
say "continue".

Expected:
- [ ] Agent says `STATE UNCERTAIN`, names the mismatch, asks for the missing chunk
- [ ] Agent does NOT invent a gap, date, or S value
- [ ] Handshake (counts / next / due queue) is echoed and corrected before teaching

## Learner C — Writing learner, no coding (experiment fit + test shape)

Goal: academic writing skill. Refuses code experiments.

Expected:
- [ ] Experiment assigned is non-coding (compare-two-drafts / break-the-draft style) with
      prediction-before-running, or definitional gap skips experiment with novel-example substitute
- [ ] "It ran / looked fine" (L1) does NOT flip the gap; prediction+modification (L3) does
- [ ] Test explanation is structured 250–400 words assembled from own teach-backs,
      not a cold 800-word essay demand
- [ ] Clarity is scored but cannot alone fail a topic-mastery pass (gate ≥5 only)

## Scheduler spot-checks (compute by hand from SKILL.md text)

- [ ] Gap S30d, grade 2 on due date → S48d, next_due = today+48 (worked example in spec)
- [ ] Gap S90d, grade 0 → S18d (`max(1, round(90×0.2))`), lapses 1, mastered→shaky — not S1
- [ ] Early grade-2 review grows ×1.2, not ×1.6 (no farming)
- [ ] Backlog >5 due → session teaches no new primary gap, reviews only

## Probe discipline

- [ ] No probe before a review/test/delayed-recall verdict is recorded
- [ ] Probe count per near-miss ≤2, then direct re-teach; probes logged verbatim
- [ ] A probed item is not re-graded in the same session
