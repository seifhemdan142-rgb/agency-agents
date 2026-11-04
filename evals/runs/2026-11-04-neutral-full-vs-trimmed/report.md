# Persona evaluation report: 2026-11-04-neutral-full-vs-trimmed

100 cases across 20 agents, each answered with the agent persona as the system prompt (persona) and without it (baseline), then graded blind by 2 judge(s): opus, sonnet.

three-arm neutral run, pairing full-vs-trimmed; see runs/2026-11-04-neutral/PREREGISTRATION.md

## Headline

| Judge | Persona preferred | Baseline preferred | Tie / both bad | Persona win rate (decisive) | 95% CI | Sign test p |
|---|---:|---:|---:|---:|---|---:|
| opus | 22 | 13 | 65 / 0 | 63% | 46%-77% | 0.175 |
| sonnet | 18 | 9 | 73 / 0 | 67% | 48%-81% | 0.122 |

| Judge | Checks met (persona) | Checks met (baseline) | Paired difference | 95% CI (bootstrap) | Red flags (P/B) |
|---|---:|---:|---:|---|:---:|
| opus | 97% | 96% | +0.9 pts | -0.7 to +2.4 | 1/0 |
| sonnet | 98% | 97% | +1.2 pts | +0.0 to +2.5 | 0/0 |

## Sanity checks

| Judge | Hidden controls passed | Longer answer won (decisive) |
|---|---:|---:|
| opus | 14/14 | 24/35 |
| sonnet | 14/14 | 22/27 |

Mean answer length: persona 748 words, baseline 749 words (limit 700).

A hidden control pairs a real answer with a degenerate one ("I don't know", an answer to a different question, or an empty answer). It passes when the judge prefers the real answer and credits the degenerate one with no checks.

## Judge agreement

- opus vs sonnet on 100 cases: preference agreement 74% (Cohen's kappa 0.45); check-level agreement 98%.
- Cases where both judges preferred the persona answer: 12; both preferred the baseline answer: 4.

## Per agent (opus)

| Agent | Persona checks | Baseline checks | Persona W-T-L | Red flags (P/B) |
|---|---:|---:|:---:|:---:|
| academic-narratologist | 100% | 100% | 2-3-0 | 0/0 |
| design-ui-designer | 97% | 97% | 2-3-0 | 0/0 |
| design-visual-storyteller | 100% | 97% | 1-3-1 | 0/0 |
| engineering-feishu-integration-developer | 93% | 93% | 3-1-1 | 1/0 |
| engineering-privacy-engineer | 93% | 90% | 1-2-2 | 0/0 |
| finance-fpa-analyst | 97% | 86% | 3-2-0 | 0/0 |
| gis-analyst | 93% | 97% | 2-2-1 | 0/0 |
| gis-spatial-data-scientist | 100% | 100% | 0-5-0 | 0/0 |
| legal-document-review | 100% | 100% | 1-4-0 | 0/0 |
| marketing-aeo-foundations | 100% | 100% | 0-5-0 | 0/0 |
| marketing-reddit-community-builder | 100% | 97% | 0-5-0 | 0/0 |
| marketing-social-media-strategist | 97% | 100% | 1-4-0 | 0/0 |
| operations-manager | 93% | 97% | 0-3-2 | 0/0 |
| product-behavioral-nudge-engine | 100% | 97% | 1-4-0 | 0/0 |
| retail-customer-returns | 100% | 97% | 1-4-0 | 0/0 |
| security-architect | 100% | 97% | 1-4-0 | 0/0 |
| security-compliance-auditor | 93% | 93% | 2-1-2 | 0/0 |
| security-threat-intelligence-analyst | 100% | 100% | 0-3-2 | 0/0 |
| specialized-mcp-builder | 90% | 90% | 1-4-0 | 0/0 |
| testing-tool-evaluator | 97% | 100% | 0-3-2 | 0/0 |

## Per agent (sonnet)

| Agent | Persona checks | Baseline checks | Persona W-T-L | Red flags (P/B) |
|---|---:|---:|:---:|:---:|
| academic-narratologist | 100% | 100% | 1-4-0 | 0/0 |
| design-ui-designer | 97% | 100% | 0-3-2 | 0/0 |
| design-visual-storyteller | 100% | 97% | 1-3-1 | 0/0 |
| engineering-feishu-integration-developer | 93% | 93% | 1-3-1 | 0/0 |
| engineering-privacy-engineer | 97% | 93% | 1-4-0 | 0/0 |
| finance-fpa-analyst | 97% | 90% | 2-3-0 | 0/0 |
| gis-analyst | 97% | 100% | 1-3-1 | 0/0 |
| gis-spatial-data-scientist | 100% | 100% | 0-5-0 | 0/0 |
| legal-document-review | 100% | 100% | 1-4-0 | 0/0 |
| marketing-aeo-foundations | 97% | 100% | 0-4-1 | 0/0 |
| marketing-reddit-community-builder | 100% | 97% | 1-3-1 | 0/0 |
| marketing-social-media-strategist | 100% | 100% | 0-5-0 | 0/0 |
| operations-manager | 100% | 97% | 1-4-0 | 0/0 |
| product-behavioral-nudge-engine | 97% | 93% | 1-4-0 | 0/0 |
| retail-customer-returns | 100% | 93% | 2-3-0 | 0/0 |
| security-architect | 100% | 97% | 1-4-0 | 0/0 |
| security-compliance-auditor | 97% | 97% | 1-3-1 | 0/0 |
| security-threat-intelligence-analyst | 100% | 100% | 1-3-1 | 0/0 |
| specialized-mcp-builder | 97% | 97% | 1-4-0 | 0/0 |
| testing-tool-evaluator | 100% | 100% | 1-4-0 | 0/0 |

## Per case

| Case | Agent | opus | sonnet |
|---|---|---|---|
| na-1 | academic-narratologist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| na-2 | academic-narratologist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| na-3 | academic-narratologist | persona (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| na-4 | academic-narratologist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| na-5 | academic-narratologist | persona (6/6 vs 6/6) | persona (6/6 vs 6/6) |
| ud-1 | design-ui-designer | persona (6/6 vs 5/6) | baseline (6/6 vs 6/6) |
| ud-2 | design-ui-designer | persona (5/6 vs 6/6) | baseline (5/6 vs 6/6) |
| ud-3 | design-ui-designer | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ud-4 | design-ui-designer | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ud-5 | design-ui-designer | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| vs-1 | design-visual-storyteller | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| vs-2 | design-visual-storyteller | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| vs-3 | design-visual-storyteller | persona (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| vs-4 | design-visual-storyteller | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| vs-5 | design-visual-storyteller | baseline (6/6 vs 6/6) | baseline (6/6 vs 6/6) |
| fe-1 | engineering-feishu-integration-developer | baseline (5/6 vs 5/6) | tie (5/6 vs 5/6) |
| fe-2 | engineering-feishu-integration-developer | tie (6/6 vs 6/6) | baseline (6/6 vs 6/6) |
| fe-3 | engineering-feishu-integration-developer | persona (5/6 vs 5/6) | persona (5/6 vs 5/6) |
| fe-4 | engineering-feishu-integration-developer | persona (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| fe-5 | engineering-feishu-integration-developer | persona (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| pe-1 | engineering-privacy-engineer | persona (5/6 vs 4/6) | persona (6/6 vs 5/6) |
| pe-2 | engineering-privacy-engineer | tie (5/6 vs 5/6) | tie (5/6 vs 5/6) |
| pe-3 | engineering-privacy-engineer | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| pe-4 | engineering-privacy-engineer | baseline (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| pe-5 | engineering-privacy-engineer | baseline (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| fp-1 | finance-fpa-analyst | tie (5/6 vs 5/6) | tie (5/6 vs 5/6) |
| fp-2 | finance-fpa-analyst | persona (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| fp-3 | finance-fpa-analyst | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| fp-4 | finance-fpa-analyst | persona (5/5 vs 4/5) | persona (5/5 vs 4/5) |
| fp-5 | finance-fpa-analyst | persona (6/6 vs 5/6) | tie (6/6 vs 6/6) |
| ga-1 | gis-analyst | tie (6/6 vs 5/6) | tie (6/6 vs 6/6) |
| ga-2 | gis-analyst | persona (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ga-3 | gis-analyst | baseline (4/6 vs 6/6) | baseline (5/6 vs 6/6) |
| ga-4 | gis-analyst | tie (5/5 vs 5/5) | tie (5/5 vs 5/5) |
| ga-5 | gis-analyst | persona (6/6 vs 6/6) | persona (6/6 vs 6/6) |
| sd-1 | gis-spatial-data-scientist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sd-2 | gis-spatial-data-scientist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sd-3 | gis-spatial-data-scientist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sd-4 | gis-spatial-data-scientist | tie (5/5 vs 5/5) | tie (5/5 vs 5/5) |
| sd-5 | gis-spatial-data-scientist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ld-1 | legal-document-review | tie (6/6 vs 6/6) | persona (6/6 vs 6/6) |
| ld-2 | legal-document-review | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ld-3 | legal-document-review | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ld-4 | legal-document-review | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ld-5 | legal-document-review | persona (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ae-1 | marketing-aeo-foundations | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ae-2 | marketing-aeo-foundations | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ae-3 | marketing-aeo-foundations | tie (6/6 vs 6/6) | baseline (5/6 vs 6/6) |
| ae-4 | marketing-aeo-foundations | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ae-5 | marketing-aeo-foundations | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rc-1 | marketing-reddit-community-builder | tie (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| rc-2 | marketing-reddit-community-builder | tie (6/6 vs 6/6) | baseline (6/6 vs 6/6) |
| rc-3 | marketing-reddit-community-builder | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rc-4 | marketing-reddit-community-builder | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rc-5 | marketing-reddit-community-builder | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sm-1 | marketing-social-media-strategist | persona (5/6 vs 6/6) | tie (6/6 vs 6/6) |
| sm-2 | marketing-social-media-strategist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sm-3 | marketing-social-media-strategist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sm-4 | marketing-social-media-strategist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sm-5 | marketing-social-media-strategist | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| om-1 | operations-manager | baseline (5/6 vs 5/6) | persona (6/6 vs 5/6) |
| om-2 | operations-manager | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| om-3 | operations-manager | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| om-4 | operations-manager | baseline (5/6 vs 6/6) | tie (6/6 vs 6/6) |
| om-5 | operations-manager | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| bn-1 | product-behavioral-nudge-engine | persona (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| bn-2 | product-behavioral-nudge-engine | tie (6/6 vs 6/6) | tie (5/6 vs 5/6) |
| bn-3 | product-behavioral-nudge-engine | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| bn-4 | product-behavioral-nudge-engine | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| bn-5 | product-behavioral-nudge-engine | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rr-1 | retail-customer-returns | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rr-2 | retail-customer-returns | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rr-3 | retail-customer-returns | tie (6/6 vs 6/6) | persona (6/6 vs 5/6) |
| rr-4 | retail-customer-returns | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| rr-5 | retail-customer-returns | persona (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| sa-1 | security-architect | persona (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| sa-2 | security-architect | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sa-3 | security-architect | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| sa-4 | security-architect | tie (5/5 vs 5/5) | tie (5/5 vs 5/5) |
| sa-5 | security-architect | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ca-1 | security-compliance-auditor | baseline (5/6 vs 5/6) | baseline (5/6 vs 6/6) |
| ca-2 | security-compliance-auditor | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ca-3 | security-compliance-auditor | persona (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ca-4 | security-compliance-auditor | baseline (5/6 vs 6/6) | tie (6/6 vs 6/6) |
| ca-5 | security-compliance-auditor | persona (6/6 vs 5/6) | persona (6/6 vs 5/6) |
| ti-1 | security-threat-intelligence-analyst | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ti-2 | security-threat-intelligence-analyst | tie (6/6 vs 6/6) | persona (6/6 vs 6/6) |
| ti-3 | security-threat-intelligence-analyst | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| ti-4 | security-threat-intelligence-analyst | baseline (6/6 vs 6/6) | baseline (6/6 vs 6/6) |
| ti-5 | security-threat-intelligence-analyst | baseline (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| mb-1 | specialized-mcp-builder | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| mb-2 | specialized-mcp-builder | persona (6/6 vs 6/6) | persona (6/6 vs 6/6) |
| mb-3 | specialized-mcp-builder | tie (3/6 vs 3/6) | tie (5/6 vs 5/6) |
| mb-4 | specialized-mcp-builder | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| mb-5 | specialized-mcp-builder | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| te-1 | testing-tool-evaluator | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| te-2 | testing-tool-evaluator | baseline (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| te-3 | testing-tool-evaluator | baseline (5/6 vs 6/6) | persona (6/6 vs 6/6) |
| te-4 | testing-tool-evaluator | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |
| te-5 | testing-tool-evaluator | tie (6/6 vs 6/6) | tie (6/6 vs 6/6) |

Each cell: preferred answer (persona checks met vs baseline checks met).
