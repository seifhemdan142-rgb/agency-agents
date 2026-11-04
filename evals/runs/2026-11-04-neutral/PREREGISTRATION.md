# Pre-registration: do agent personas help, and does the role framing matter?

Written 2026-11-04 (Asia/Riyadh), before any task was written, any answer produced or any verdict given. Nothing below changes after this point except through a dated note in the "Deviations" section.

## Why this run exists

The earlier runs in this folder tested personas that the same author wrote, on questions the same author wrote. A maintainer comment on issue #1229 (AndreVianna, 2026-11-03) asked a further question: if you keep an agent's practical instructions but drop the role/persona framing, does the preference hold? This run answers both questions on the project's own agents, with tasks written by someone who never saw the agent files.

## Questions

- **Q1 (Andre's).** Does removing the role/persona framing from an agent change answer quality? Pairing: **full vs trimmed**.
- **Q2.** Do an agent's practical instructions improve answers over no system prompt at all? Pairing: **trimmed vs plain**.
- **Q3 (replication).** Does the full agent beat no system prompt on independent tasks? Pairing: **full vs plain**.

## Agents

- Population: the 279 agent files present in the upstream repository `msitarzewski/agency-agents` at its 2026-10-24 head that also exist at the same path in this fork, excluding every agent that has a case file in `evals/cases/` or `evals/cases-deliverables/` (those were written by the fork's author).
- Sample: 20 agents by simple random sampling, Python `random.Random(20261104).sample(sorted(pool), 20)`. The draw is recorded in `sample.json`. No agent is replaced or excluded after the draw. If an agent turns out to be unusable (for example its file is empty), it is reported as a failed case for all arms, not swapped.

The 20 drawn: gis-analyst, product-behavioral-nudge-engine, security-architect, specialized-mcp-builder, design-ui-designer, gis-spatial-data-scientist, security-threat-intelligence-analyst, academic-narratologist, testing-tool-evaluator, engineering-feishu-integration-developer, operations-manager, security-compliance-auditor, design-visual-storyteller, legal-document-review, finance-fpa-analyst, retail-customer-returns, marketing-aeo-foundations, engineering-privacy-engineer, marketing-reddit-community-builder, marketing-social-media-strategist.

## The three arms

1. **full** — the agent file minus its YAML frontmatter, used verbatim as the system prompt (what the kit's `persona_body` returns).
2. **trimmed** — the same text with the role/persona framing removed by a script, `trim.py`, applied identically to every agent and logged per agent (`variants/trim_log.json`: what was removed, word counts before and after). The rule:
   - remove the H1 title line;
   - remove everything between the H1 and the first H2 (the "You are **X**, the person who…" introduction);
   - remove every H2 section whose heading, after stripping emoji and punctuation and lower-casing, contains any of: `identity`, `personality`, `communication style`, `learning & memory`, `learning and memory`;
   - keep every other section verbatim (core mission, critical rules, deliverables, workflow, success metrics, advanced capabilities, domain expertise, and so on), including second-person phrasing inside them.
   The rule is mechanical so that nobody chooses, agent by agent, what counts as "persona".
3. **plain** — no agent text at all.

Every arm receives the identical user message, including the kit's word limit line, and the identical wrapper instruction: answer the user message directly, as the reply the user would receive, nothing else. The wrapper is in `answerer_prompt.md`.

## Tasks

- 100 tasks: 5 per agent, in `evals/cases-neutral/<stem>.yaml`, validated by `evalkit.py validate`.
- Written by a fresh task-writer per agent (one per agent, 20 in all) that is given only the agent's **name, category and one-line frontmatter description**, never the agent body, never another agent, and never the trimming rule. The writer's instructions are in `taskwriter_prompt.md`.
- Mix per agent: 3 **deliverable** tasks (the user asks for a written artifact: a plan, memo, spec, procedure, review, analysis) and 2 **advisory** tasks (a question whose good answer turns on a judgment call or specific domain facts). Each task has 4–6 checks and 0–2 red flags. Checks must be verifiable from the answer alone (names X, computes Y, flags Z), not matters of style.
- Review: a separate reviewer (a different model from the writer) reads each case file without the agent body and flags any check that asserts a fact it is not confident is true, or that rewards style rather than substance. Flagged checks are rewritten or deleted before any answer is produced; the review log is kept in `task_review.json`. No check is edited after the first answer exists.
- Word limit: 700 words, the same for every task and every arm.

## Answers

- Answerer: the Agent tool's `opus` model (the same family as the earlier runs), one fresh sub-agent per (agent, arm): 60 in all. A sub-agent answers that agent's 5 tasks and nothing else. It is told not to use tools and not to read files; it returns the answers as JSON in its final message, and the orchestrator writes them to `answers/<stem>.<arm>.json`.
- Answers that exceed 1.2× the word limit are sent back once to the same sub-agent with the instruction to cut to the limit. If still over, the answer is kept as is and listed in the findings.
- The served model ID is not observable from inside the Agent tool; this is a known limitation.

## Judging

- Two judges, as in the earlier runs: `opus` (same model as the answerer) and `sonnet`. Each is a fresh sub-agent per packet, given the packet text inline and the kit's judge instructions unchanged. Judges see answers only as A and B in random order (the kit's `pack`), with hidden controls at the kit's default rate (about one per six cases).
- Each pairing is scored as its own kit run (`runs/2026-11-04-neutral-<pairing>/`), reusing the same answer files: the kit's "persona" slot holds the first-named arm and "baseline" the second. Packets hold 3 agents (15 tasks plus controls); the last packet holds 2.
- The blinding key lives outside the repository until every verdict for that pairing is on disk.

## Finish line (decided now)

Per pairing, per judge, the primary measure is the **blind preference over decisive verdicts** (ties and both-bad excluded), with an exact two-sided sign test and a Wilson 95% interval on the win rate.

- **Detected difference:** both judges reach p < 0.05 in the same direction.
- **Suggestive:** one judge reaches p < 0.05 and the other leans the same way (win rate on the same side of 50%).
- **No detectable difference:** anything else, including the two judges leaning opposite ways.

Secondary measures, reported but not used to declare a result: paired difference in checks met (bootstrap 95% interval), red flags per arm, whether the longer answer tended to win, and judge agreement (Cohen's kappa).

Validity gates:
- A judge's verdicts count toward the finish line only if it passes every hidden control in that pairing (prefers the real answer and credits the degenerate one with zero checks). A failing judge's verdicts are still reported.
- The pilot (the first two agents in `sample.json`, all three arms, both judges) exists to prove the pipeline. Its answers and verdicts are kept in the main analysis only if no prompt, rule or script changed after the pilot. Any change discards the pilot data and re-runs those agents.

## Predictions (written before data)

- P1: **full vs trimmed** shows no detectable difference; most verdicts are ties and both judges' win rates fall between 40% and 60%.
- P2: **trimmed vs plain** is at most suggestive in favour of trimmed; a detected difference would surprise me.
- P3: **full vs plain** looks like P2.
- P4: checks met differ by less than 3 points in every pairing.
- P5: no arm produces more than 2 red flags in total; if any arm does, it is plain (invented figures in deliverable tasks).

## What this run cannot show

The judges are language models, not human experts, and their agreement with human experts is unmeasured. The task writers are also language models; they are independent of the agent text, not of the model family. The answerer runs inside a coding harness whose own system prompt is present in all three arms, so "plain" means "no agent text", not "no system prompt". Three to five tasks per agent can expose a broken agent but cannot rank agents against each other; the pooled numbers are the finding.

## Deviations

- **2026-11-04 05:05 (before any answer existed).** Answerers and judges receive their material by reading one file (`prompts/<stem>.<arm>.md` for answerers; the packet `.md` for judges) instead of inline text, so that the orchestrator does not have to re-emit 36,000 words of agent text. Each sub-agent's transcript is audited: the only tool calls allowed are that single Read and the hand-back. The content is identical to the inline design. The three pairing runs use seeds 20261104, 20261105 and 20261106 so that A/B sides are shuffled independently per pairing.
- **2026-11-04 05:30 (after scoring; recorded for completeness, nothing below changed a rule).**
  - The over-length rule was applied to 71 replies (27 full, 23 trimmed, 21 plain); all came back under 840 words, so the "kept as is" clause was never used. Log: `trim_log_answers.json`.
  - Three of 684 judged items came back with the wrong number of booleans and could not be parsed. The same judge sub-agent was asked to re-emit that one item in the correct shape; preference and the existing booleans were unchanged in all three. Log: `verdict_fix_log.json`. The pre-registration had no rule for an unparseable verdict.
  - Judges read the ~25,000-word packet in 3–5 chunks (repeated Read calls of the one permitted file); the audit treats repeated reads of that file as allowed.
  - The served model ID is visible in the sub-agent transcripts after all (`claude-opus-5-5` for every answerer and Opus judge, `claude-sonnet-5-5` for every Sonnet judge), so the limitation stated above did not apply.
  - No prompt, rule or pipeline script changed after the pilot, so the pilot stays in the main analysis. Helper scripts for job registration, collection, analysis and the figure were added afterwards; none touches how answers are produced, cut, packed or judged.
- **2026-11-04 05:50 (corrections after an independent read-only check of the write-up against the data).**
  - The first deviation entry is labelled 05:05 but the file-based mechanism was in place from 04:57, when the prompt files were written; the first answer file dates from 05:01 and the entry was written at 05:05, after the pilot's answers and verdicts existed. The mechanism preceded every answer; the label did not.
  - `sample.json` no longer matches the hash stamped at 04:50:54 because a case-id `prefix` field was added to each entry at 04:51:13 to hand each task-writer its prefix. Removing that field reproduces the stamped hash exactly, so the draw is unchanged.
  - "Packets hold 3 agents; the last packet holds 2" is reversed: the first packet (the pilot, agents 1–2) holds 2 agents (12 items), packets 2–7 hold 3 (17 items each).
  - `PILOT_NOTE.txt` says "~05:45"; it was written at 05:05.
  - P5 does not say whether "red flags in total" is counted per judge per run (the kit's unit) or as flagged verdicts summed over judges and pairings; FINDINGS.md reports both counts.
