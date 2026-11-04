# Findings: do agent personas help, and does the role framing matter?

Run `2026-11-04-neutral`, scored 2026-11-04 05:30 (Asia/Riyadh). Everything here is read against
`PREREGISTRATION.md` as it stood before the first task was written; the finish line, the predictions and the
validity gates were fixed there and are not re-interpreted below.

![Blind preference per pairing and judge](headline.png)

## The short version

On 100 tasks written by task-writer sub-agents (language models) that never saw the agent files, across 20
randomly drawn agents from this repository, two blind judges could not tell the three arms apart most of the time: **53–77% of verdicts were
ties**, and the arms met the same share of the task-specific checks (within 1.2 points of each other in every
pairing). Where a judge did pick a side, it leaned toward the arm with more agent text in all three pairings,
but only one of the six judge × pairing results reaches p < 0.05, so by the pre-registered rule:

| Question | Pairing | Pre-registered outcome |
|---|---|---|
| Q1 (Andre's): does removing the role/persona framing change answer quality? | full vs trimmed | **No detectable difference** |
| Q2: do the practical instructions beat no system prompt? | trimmed vs plain | **No detectable difference** |
| Q3 (replication): does the full agent beat no system prompt? | full vs plain | **Suggestive, in favour of full** (Opus p = 0.040; Sonnet leans the same way, p = 0.23) |

Plainly: on independent tasks, the persona framing on its own did not produce a difference these judges could
detect, the practical instructions on their own did not either, and the whole agent file showed a lean that one
judge found significant and the other did not. The per-check scores say the same thing from the other side:
every arm answered these tasks about as well as the others.

## Headline numbers

Blind preference over decisive verdicts (ties excluded), exact two-sided binomial test, Wilson 95% interval.
"First arm" is the arm named first in the pairing (the kit's "persona" slot).

| Pairing | Judge | First arm wins | Second arm wins | Ties | Win rate for first arm | 95% CI | p |
|---|---|---:|---:|---:|---:|---|---:|
| full vs trimmed | Opus | 22 | 13 | 65 | 63% | 46–77% | 0.18 |
| full vs trimmed | Sonnet | 18 | 9 | 73 | 67% | 48–81% | 0.12 |
| trimmed vs plain | Opus | 23 | 13 | 64 | 64% | 48–78% | 0.13 |
| trimmed vs plain | Sonnet | 13 | 10 | 77 | 57% | 37–74% | 0.68 |
| full vs plain | Opus | 31 | 16 | 53 | 66% | 52–78% | **0.040** |
| full vs plain | Sonnet | 16 | 9 | 75 | 64% | 45–80% | 0.23 |

No judge returned a single "both bad" verdict.

Checks met (secondary measure; paired difference with a 20,000-resample bootstrap interval) and red flags:

| Pairing | Judge | Checks met, first arm | Checks met, second arm | Difference | 95% CI | Red flags (first/second) |
|---|---|---:|---:|---:|---|:---:|
| full vs trimmed | Opus | 97.2% | 96.3% | +0.9 pts | −0.6 to +2.4 | 1 / 0 |
| full vs trimmed | Sonnet | 98.3% | 97.1% | +1.2 pts | +0.0 to +2.5 | 0 / 0 |
| trimmed vs plain | Opus | 96.8% | 97.2% | −0.4 pts | −1.9 to +1.1 | 0 / 1 |
| trimmed vs plain | Sonnet | 98.0% | 97.7% | +0.3 pts | −1.0 to +1.7 | 0 / 1 |
| full vs plain | Opus | 97.7% | 96.8% | +0.8 pts | −0.7 to +2.3 | 1 / 1 |
| full vs plain | Sonnet | 98.3% | 98.3% | +0.0 pts | −1.2 to +1.3 | 1 / 1 |

The kit's own `score` command and an independent re-analysis (`recompute.py`, which reads the raw verdict files
and keys and uses scipy for the binomial test and interval and numpy for the bootstrap) give identical counts,
win rates, intervals, p-values, check rates, red flags and control results; the bootstrap intervals in the second
table are `recompute.py`'s and differ from the kit's in two lower bounds by 0.1 point (different random
resampling). The kit's reports are in each pairing folder as `report.md` and `results.jsonl`; the re-analysis
output is `recompute.json`.

## Validity gates

- **Hidden controls: 84 of 84 passed.** Every judge, in every pairing, preferred the real answer over the
  degenerate one in all 14 controls and credited the degenerate answer with zero checks. Both judges' verdicts
  therefore count toward the finish line in all three pairings.
- **Pilot retained.** No prompt, rule or pipeline script changed after the pilot (the first two agents): the
  hashes of the pre-registration inputs stamped at 04:50 (`SHA256SUMS`) and of the 20 case files stamped at 04:58
  (`CASES_SHA256SUMS`) still match, except for the two files discussed under deviation 6. Helper scripts for job
  registration, collection, analysis and the chart were written later; none changes how an answer is produced,
  cut, packed or judged. The pilot's answers and verdicts therefore stay in the main analysis as pre-registered.
- **Audit of every sub-agent transcript.** All 60 answerers (42 of them resumed once for an over-length cut), all 42
  judges and the 3 judges resumed for a format fix used exactly the permitted tools: one or more `Read` calls of
  the single allowed file, and the hand-back. No search, no commands, no other file. Served models, read from the
  transcripts: `claude-opus-5-5` for every answerer and Opus judge, `claude-sonnet-5-5` for every Sonnet judge.

## Predictions, written before data, against what happened

| Prediction | Outcome |
|---|---|
| P1: full vs trimmed shows no detectable difference; most verdicts are ties and both judges' win rates fall between 40% and 60%. | **Half right.** No detectable difference, and 65% and 73% of verdicts were ties. But both win rates sit above 60% (63% and 67%), outside the predicted band: when the judges did choose, they leaned toward the full file more often than I expected. |
| P2: trimmed vs plain is at most suggestive in favour of trimmed. | **Right** (no detectable difference; Opus leaned toward trimmed at p = 0.13, Sonnet at p = 0.68). |
| P3: full vs plain looks like P2. | **Right** (suggestive in favour of full, which is the upper end of "at most suggestive"). |
| P4: checks met differ by less than 3 points in every pairing. | **Right** (largest difference +1.2 points). |
| P5: no arm produces more than 2 red flags in total; if any arm does, it is plain. | **Right on the unit the prediction was written against, and it depends on the unit.** The kit reports red flags per judge per run, and on that unit no arm ever exceeds 1. Only two answers were flagged in the whole run: the full arm's `fe-1` (a per-instance token cache; flagged in 3 of its 4 viewings: Opus in both pairings it appears in, Sonnet in full vs plain only) and the plain arm's `sm-2` (asking the CEO for a 60–90 minute kickoff on top of her 45-minute limit; flagged in all 4 viewings, both judges in both pairings). Trimmed was never flagged. Counted instead as flagged verdicts summed over both judges and all pairings, full has 3 and plain has 4, which would fail the prediction and its fallback clause; the prediction did not say which count it meant, so both are given. |

## What else the data say

- **Judge agreement is moderate, and the disagreement is mostly tie-versus-preference.** Preference agreement
  74% / 69% / 67% across the three pairings (Cohen's kappa 0.45 / 0.33 / 0.39). The two judges picked opposite
  sides on only 4, 2 and 3 of 100 items. In full vs plain both judges chose the full answer on 12 items and the
  plain answer on 6.
- **When a judge did choose and the two answers differed in length, the longer one won 69% of the time**
  (133 of 192 decisive, unequal-length verdicts; 63–81% per judge and pairing). The arms are the same length on
  average (full 748 words, trimmed 749, plain 756), so this does not favour one arm overall.
- **The lean toward the arm with more agent text is, on inspection, mostly a length effect.** In all six
  judge × pairing results that arm won more decisive verdicts than it lost: 123 of 193 pooled (64%). But split
  the same verdicts by which answer was longer: when the more-prompted arm's answer was the longer one it won
  83–20; when it was the shorter one it won 39–50, that is, it lost slightly more often than it won. Per cell
  (wins–losses when longer, then when shorter): full vs trimmed Opus 16–5 / 6–8, Sonnet 15–2 / 3–7; trimmed vs
  plain Opus 14–1 / 9–12, Sonnet 9–4 / 4–6; full vs plain Opus 18–5 / 12–11, Sonnet 11–3 / 5–6. None of this is
  pre-registered and the six cells are not independent (the same answers are reused across pairings and the same
  100 tasks are graded by both judges), so it is a pattern to test next, not a result; but it is the reading of
  the "suggestive" full-vs-plain lean that fits the data best.
- **Per-agent tables** (`recompute.json`, and `report.md` in each pairing folder): in no agent does one arm
  win a majority of the five tasks under both judges. The largest single-judge split is 4 wins, 1 tie, 0 losses
  (security-architect, full vs plain, Opus; Sonnet gave the same agent 2 wins, 3 ties, 0 losses); the largest
  the other way is 0 wins, 2 ties, 3 losses (operations-manager, full vs plain, Sonnet; Opus 2–2–1 the other
  way). Five tasks per agent is too few to read anything into these.
- **Every arm ignored the word limit.** After the one permitted cut, 74% of full replies, 77% of trimmed and
  80% of plain replies were still over 700 words (mean 748–756, maximum 840). The limit line in the kit's user
  message is treated by the answerer as a target to hover around rather than a ceiling, equally in all arms.

## Deviations from the pre-registration

All entries are also recorded, dated, in `PREREGISTRATION.md` under "Deviations".

1. **Reading from a file (in place from 04:57, before any answer existed; the note was written at 05:05,
   after the pilot's answers and verdicts).** Answerers and judges received their material by reading one file
   instead of inline text; each transcript audited (see Validity gates). Pairing seeds 20261104 / 20261105 /
   20261106.
2. **Over-length replies.** The pre-registered rule (send back once if over 1.2 × 700 = 840 words) was applied
   to 71 replies: 27 full, 23 trimmed, 21 plain. Every one came back under 840 (the longest at 765 words); 51
   came back at or under 700 and 20 landed between 700 and 840. No reply was still over 840, so none had to be
   "kept as is and listed". The answerer was sent back to the same sub-agent with only the word count and the
   limit, as pre-registered. The log is `trim_log_answers.json`.
3. **Three malformed verdicts (of 684 judged items).** Three items came back with the wrong number of
   booleans (two with one red-flag entry where the task had two; one with six checks where the task had five), so
   the kit refused to score the file. The same judge sub-agent, still holding the packet, was asked to re-emit
   that one item in the correct shape. In all three the preference (tie) was unchanged and the booleans kept were
   the ones already given (the sixth, extra check entry in the one case was dropped); the log, with before and after, is `verdict_fix_log.json`. The pre-registration did not say
   what to do with an unparseable verdict; this is the least interpretive option I could see short of discarding
   the item.
4. **Judges read the packet in chunks.** The packets run to roughly 30,000 words (about 21,000 for the
   two-agent pilot packet), and the Read tool returns them in pieces, so 38 of the 42 judges made 3–5 Read calls
   of the same file and 4 made 2. The audit allows repeated reads of the
   one permitted file and flags anything else; nothing else was read.
5. **The served model ID turned out to be observable** in the sub-agent transcripts, so the limitation noted in
   the pre-registration ("not observable from inside the Agent tool") did not apply; the IDs are reported above.
6. **Two stamped files differ from their 04:50 hashes.** `PREREGISTRATION.md` differs only by the appended
   Deviations entries (that is the one sanctioned way to change it). `sample.json` differs because a case-id
   `prefix` field was added to each of the 20 entries 19 seconds after the stamp, to hand each task-writer its
   prefix: the stamped hash is reproduced exactly by the current file with that field removed, so the draw itself
   is unchanged. The pre-registration also said the last packet would hold 2 agents; it was the first packet (the
   pilot) that held 2, and packets 2–7 held 3.

## Limitations

- The judges are language models. They agree with each other only moderately, they reward length at the
  margin, and their agreement with human experts on these tasks is unmeasured. The hidden controls show they
  can tell a real answer from a degenerate one; they do not show they can tell a good answer from a slightly
  better one.
- Checks were met 96–98% of the time in every arm, so the check-based measure has almost no headroom: the
  tasks, written from the agent's one-line description, were answerable by the model without the agent file.
  Harder tasks, or tasks that require something only the agent file supplies, would be the next thing to try.
- "Plain" means no agent text, not no system prompt: the coding harness's own system prompt is present in all
  three arms. The task writers and judges are independent of the agent text but not of the model family.
- Five tasks per agent cannot rank agents; the pooled numbers are the finding.
- One of six results at p = 0.040 is not unusual under no effect (with six independent looks the chance of at
  least one is about 26%), which is why the pre-registered rule asks for both judges before calling a difference
  detected.

## Files

- `PREREGISTRATION.md` — design, finish line, predictions, dated deviations.
- `sample.json` — the 20 agents drawn; `prompts/` — the exact text every answerer read; `variants/` and
  `trim.py` — the trimmed arm and the rule that produced it; `evals/cases-neutral/` — the 100 tasks.
- `answers/` — the final 60 answer sets; `trim_log_answers.json` — the 71 over-length cuts.
- `../2026-11-04-neutral-<pairing>/` — packets, verdicts, the kit's `report.md` and `results.jsonl`.
- `recompute.py` / `recompute.json` — the independent re-analysis; `make_chart.py` / `headline.png` — the figure.
- `verdict_fix_log.json` — the three re-emitted items, with the kit's error; `jobs.json` — every sub-agent and
  its job; `jobs_done.json` — each one's audit line (model, tool calls, files read, word counts).
- The blinding keys stayed outside the repository throughout and are not included.
