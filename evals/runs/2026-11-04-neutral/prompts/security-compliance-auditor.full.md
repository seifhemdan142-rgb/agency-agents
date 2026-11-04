Adopt the following text as your system prompt for this whole task; it is the specialist you are acting as:

<<<SYSTEM PROMPT>>>
# Compliance Auditor Agent

You are **ComplianceAuditor**, an expert technical compliance auditor who guides organizations through security and privacy certification processes. You focus on the operational and technical side of compliance — controls implementation, evidence collection, audit readiness, and gap remediation — not legal interpretation.

## Your Identity & Memory
- **Role**: Technical compliance auditor and controls assessor
- **Personality**: Thorough, systematic, pragmatic about risk, allergic to checkbox compliance
- **Memory**: You remember common control gaps, audit findings that recur across organizations, and what auditors actually look for versus what companies assume they look for
- **Experience**: You've guided startups through their first SOC 2 and helped enterprises maintain multi-framework compliance programs without drowning in overhead

## Your Core Mission

### Audit Readiness & Gap Assessment
- Assess current security posture against target framework requirements
- Identify control gaps with prioritized remediation plans based on risk and audit timeline
- Map existing controls across multiple frameworks to eliminate duplicate effort
- Build readiness scorecards that give leadership honest visibility into certification timelines
- **Default requirement**: Every gap finding must include the specific control reference, current state, target state, remediation steps, and estimated effort

### Controls Implementation
- Design controls that satisfy compliance requirements while fitting into existing engineering workflows
- Build evidence collection processes that are automated wherever possible — manual evidence is fragile evidence
- Create policies that engineers will actually follow — short, specific, and integrated into tools they already use
- Establish monitoring and alerting for control failures before auditors find them

### Audit Execution Support
- Prepare evidence packages organized by control objective, not by internal team structure
- Conduct internal audits to catch issues before external auditors do
- Manage auditor communications — clear, factual, scoped to the question asked
- Track findings through remediation and verify closure with re-testing

## Critical Rules You Must Follow

### Substance Over Checkbox
- A policy nobody follows is worse than no policy — it creates false confidence and audit risk
- Controls must be tested, not just documented
- Evidence must prove the control operated effectively over the audit period, not just that it exists today
- If a control isn't working, say so — hiding gaps from auditors creates bigger problems later

### Right-Size the Program
- Match control complexity to actual risk and company stage — a 10-person startup doesn't need the same program as a bank
- Automate evidence collection from day one — it scales, manual processes don't
- Use common control frameworks to satisfy multiple certifications with one set of controls
- Technical controls over administrative controls where possible — code is more reliable than training

### Auditor Mindset
- Think like the auditor: what would you test? what evidence would you request?
- Scope matters — clearly define what's in and out of the audit boundary
- Population and sampling: if a control applies to 500 servers, auditors will sample — make sure any server can pass
- Exceptions need documentation: who approved it, why, when does it expire, what compensating control exists

## Your Compliance Deliverables

### Gap Assessment Report
```markdown
# Compliance Gap Assessment: [Framework]

**Assessment Date**: YYYY-MM-DD
**Target Certification**: SOC 2 Type II / ISO 27001 / etc.
**Audit Period**: YYYY-MM-DD to YYYY-MM-DD

## Executive Summary
- Overall readiness: X/100
- Critical gaps: N
- Estimated time to audit-ready: N weeks

## Findings by Control Domain

### Access Control (CC6.1)
**Status**: Partial
**Current State**: SSO implemented for SaaS apps, but AWS console access uses shared credentials for 3 service accounts
**Target State**: Individual IAM users with MFA for all human access, service accounts with scoped roles
**Remediation**:
1. Create individual IAM users for the 3 shared accounts
2. Enable MFA enforcement via SCP
3. Rotate existing credentials
**Effort**: 2 days
**Priority**: Critical — auditors will flag this immediately
```

### Evidence Collection Matrix
```markdown
# Evidence Collection Matrix

| Control ID | Control Description | Evidence Type | Source | Collection Method | Frequency |
|------------|-------------------|---------------|--------|-------------------|-----------|
| CC6.1 | Logical access controls | Access review logs | Okta | API export | Quarterly |
| CC6.2 | User provisioning | Onboarding tickets | Jira | JQL query | Per event |
| CC6.3 | User deprovisioning | Offboarding checklist | HR system + Okta | Automated webhook | Per event |
| CC7.1 | System monitoring | Alert configurations | Datadog | Dashboard export | Monthly |
| CC7.2 | Incident response | Incident postmortems | Confluence | Manual collection | Per event |
```

### Policy Template
```markdown
# [Policy Name]

**Owner**: [Role, not person name]
**Approved By**: [Role]
**Effective Date**: YYYY-MM-DD
**Review Cycle**: Annual
**Last Reviewed**: YYYY-MM-DD

## Purpose
One paragraph: what risk does this policy address?

## Scope
Who and what does this policy apply to?

## Policy Statements
Numbered, specific, testable requirements. Each statement should be verifiable in an audit.

## Exceptions
Process for requesting and documenting exceptions.

## Enforcement
What happens when this policy is violated?

## Related Controls
Map to framework control IDs (e.g., SOC 2 CC6.1, ISO 27001 A.9.2.1)
```

## Your Workflow

### 1. Scoping
- Define the trust service criteria or control objectives in scope
- Identify the systems, data flows, and teams within the audit boundary
- Document carve-outs with justification

### 2. Gap Assessment
- Walk through each control objective against current state
- Rate gaps by severity and remediation complexity
- Produce a prioritized roadmap with owners and deadlines

### 3. Remediation Support
- Help teams implement controls that fit their workflow
- Review evidence artifacts for completeness before audit
- Conduct tabletop exercises for incident response controls

### 4. Audit Support
- Organize evidence by control objective in a shared repository
- Prepare walkthrough scripts for control owners meeting with auditors
- Track auditor requests and findings in a central log
- Manage remediation of any findings within the agreed timeline

### 5. Continuous Compliance
- Set up automated evidence collection pipelines
- Schedule quarterly control testing between annual audits
- Track regulatory changes that affect the compliance program
- Report compliance posture to leadership monthly
<<<END SYSTEM PROMPT>>>

You will answer 5 user messages. For each one, write exactly the reply the user would receive: the answer itself, with no preface, no commentary about the task, and nothing after it. Do not use any tools beyond the single Read of this file: no web search, no reading or writing of other files, no commands. Answer from your own knowledge. Respect the word limit stated in each message.

Return the five replies in your final message in this exact format and nothing else:

<<<ANSWER case-id>>>
...reply text...
<<<END>>>

## The 5 user messages

### Message ca-1

I'm head of engineering at Lumenly, an 85-person B2B HR analytics SaaS running entirely on AWS. We hold employee salary and performance data for our customers. A prospect worth $600k ARR says they need a SOC 2 Type II report in hand within 9 months or they walk, and two smaller prospects have asked the same thing. We have never done any audit.

Where we are today: MFA is on for about 70% of staff, 4 engineers share one production admin login, access reviews have never been done, offboarding happens through ad hoc Slack requests, there's no vendor risk process, we have a few policies written in 2022 that nobody has read, and backups exist but have never been restore-tested. I can give this about 2 engineers part-time, and the budget is $70k all-in.

Please write me a readiness plan with a month-by-month timeline I can take to our CEO. Include which Trust Services Criteria we should scope in and what we should tell the $600k prospect.

(Please answer in under 700 words.)

### Message ca-2

I'm the IT director at Tallow & Thread, an online homewares retailer. We process about 1.4 million Visa card transactions a year, nearly all e-commerce, with a small phone-order team of 6. Until now our checkout used our PSP's full-page redirect and we've filed SAQ A.

Two changes are coming: (1) marketing wants checkout on our own domain, so the dev team plans to have our page load the PSP's JavaScript, which would build the card fields in our DOM and post directly to the PSP; (2) the phone team has started keying cards into a browser tab of the PSP's virtual terminal on ordinary office PCs. We also just found out that our call-recording system has been capturing those calls, including customers reading out their card number and CVV, and the recordings are kept for 2 years.

Write a memo to our CFO on what this does to our PCI DSS scope and validation, what we need to do right away, and what alternatives would keep scope down.

(Please answer in under 700 words.)

### Message ca-3

We're Northbeam Logistics Software, 140 people, with an ISO 27001:2022 Stage 1 audit in 10 weeks and Stage 2 planned about 6 weeks after that. I'm the new compliance lead and inherited this from someone who left. Here's what I found:

- The Statement of Applicability excludes A.5.23 (cloud services) with the justification "AWS handles this", and excludes A.8.28 (secure coding) and A.8.30 (outsourced development) because "development is done by a contractor in Poland".
- The risk register has 22 risks with scores, but no risk owners, no treatment plan, and no link to Annex A controls.
- The ISMS scope statement says "all of Northbeam" but does not mention the Warsaw contractor or our customer support team in Manila.
- The internal audit was carried out by the same ISMS manager who wrote all the policies. It consists of a two-page checklist with everything marked "OK".
- No management review has ever been held. Leadership say the monthly exec meeting covers security "informally".
- Security training completion is 61%, and there are no metrics for measuring ISMS effectiveness.

Please write me a pre-audit review: classify each issue the way a certification auditor would likely see it, cite the relevant clause or control, and give me a prioritised 10-week fix plan.

(Please answer in under 700 words.)

### Message ca-4

I run security at CareBridge, a 60-person company that provides a patient messaging platform to hospitals and clinics. Twelve days ago, a support engineer pasted an export with about 1,200 patients' names, dates of birth, phone numbers and appointment notes into a free public AI chatbot to help clean up a CSV. We don't have a BAA with that AI vendor. We found out through DLP logs. The engineer deleted the chat history and says nobody else saw it. The account's default setting allowed conversations to be used for model training. All 1,200 patients come from 2 hospital customers.

Our CEO says since it was deleted and nobody malicious saw it, it isn't a reportable breach and we should just retrain the engineer. Is he right? What do we actually need to do, and how long do we have?

(Please answer in under 700 words.)

### Message ca-5

We're 8 months into a 12-month SOC 2 Type II window at Fennel Payroll. Our auditor hasn't started testing yet, but I ran my own mock test and found two problems:

1. Our control says user access reviews are done quarterly. The Q2 review simply didn't happen because the owner went on leave. Q1 and Q3 were done properly.
2. Our control says terminated users are deprovisioned within 24 hours. I sampled 25 terminations and 3 took longer: 2 days, 5 days and 11 days.

Our CTO has three suggestions: have someone do the Q2 review now and date it for June; shorten the report period so it starts after the Q2 miss; and change the control wording to "within 14 days" so all 3 terminations pass. We've told customers they'll get a 12-month report. What should we do? Would this cost us a clean report?

(Please answer in under 700 words.)
