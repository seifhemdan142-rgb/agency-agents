# Draft reply for issue #1229 (for Seif's approval; not posted)

Replace `<link>` with the folder's URL once the run is pushed to the fork. Everything else is checked against
`FINDINGS.md` and `recompute.json`.

---

Ran it. Three arms on 20 agents drawn at random from this repo (seed 20261104, 279-file pool, agents with
earlier hand-written cases excluded), 5 tasks each, written by a fresh task-writer sub-agent (a model, not a person) that saw only the agent's
name, category and one-line description, with the finish line and predictions written down before the first task existed.

- **full** — the agent file as is
- **trimmed** — the same file with the role framing removed by one mechanical rule for every agent: the H1, the "You are X" intro, and any H2 whose heading contains *identity*, *personality*, *communication style* or *learning & memory*. Core mission, critical rules, workflow, deliverables, success metrics and domain sections stay verbatim. Trim log per agent is in the folder.
- **plain** — no agent text

Same user message and 700-word limit in all arms; two blind judges (Opus and Sonnet), hidden controls, ties allowed. Decisive verdicts only, Wilson 95% interval, exact two-sided test:

| Pairing | Judge | W – tie – L | Win rate | 95% CI | p |
|---|---|---|---:|---|---:|
| full vs trimmed | Opus | 22 – 65 – 13 | 63% full | 46–77% | 0.18 |
| full vs trimmed | Sonnet | 18 – 73 – 9 | 67% full | 48–81% | 0.12 |
| trimmed vs plain | Opus | 23 – 64 – 13 | 64% trimmed | 48–78% | 0.13 |
| trimmed vs plain | Sonnet | 13 – 77 – 10 | 57% trimmed | 37–74% | 0.68 |
| full vs plain | Opus | 31 – 53 – 16 | 66% full | 52–78% | 0.040 |
| full vs plain | Sonnet | 16 – 75 – 9 | 64% full | 45–80% | 0.23 |

So, to your question: with the persona framing removed and the practical instructions kept, there is no detectable difference. Most verdicts are ties; when the judges do choose they lean toward the full file, but neither judge reaches p < 0.05 (0.18 and 0.12), and the per-task checks are met 96–98% of the time in every arm (differences of 0–1.2 points). Only the full-vs-plain pairing reaches p < 0.05, and only for one judge, so by the pre-registered rule it is "suggestive", not "detected". All 84 hidden controls passed.

Two things worth knowing before reading more into it. These judges prefer the longer answer in 69% of decisive verdicts where lengths differ; arm lengths are balanced (748–756 words), but the lean toward the more-prompted arm shows up only where its answer was also the longer one (83–20 pooled) and reverses where it was shorter (39–50), so the lean reads as length more than prompt. And the tasks turned out easy enough that the model answers them well without any agent file, which is a ceiling problem for the check-based measure. Harder tasks, or ones that need something only the agent file supplies, would be the next step.

Pre-registration, prompts, the trim rule, all 300 answers, verdicts and the kit's reports are at `<link>`.

---

*Notes for Seif, not part of the reply:* this says what was found and where to look, nothing more. It does not
ask for anything, does not mention merging the kit, and makes no claim beyond the numbers in `FINDINGS.md`.
If you want it shorter, the table plus the paragraph starting "So, to your question" stands on its own.
