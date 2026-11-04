#!/usr/bin/env python3
"""merge_trim.py JOBID — after a re-ask, replace the over-length replies with the trimmed ones from the agent's latest hand-back."""
import json, os, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import harvest
jid = sys.argv[1]
jobs = json.load(open(HERE / "jobs.json")); j = jobs[jid]
tr = Path("/tmp/claude-0/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/tasks") / f"{jid}.output"
os.environ["ALLOW_READ"] = f"prompts/{j['stem']}.{j['arm']}.md"
a = harvest.audit(harvest.load(tr))
hb = a["handback"] or ""
found = dict(re.findall(r"<<<ANSWER\s+([a-z0-9]+-[a-z0-9]+)>>>\s*\n(.*?)\n\s*<<<END>{2,3}", hb, re.S))
out = HERE / "answers" / f"{j['stem']}.{j['arm']}.json"
data = json.load(open(out))
log_p = HERE / "trim_log_answers.json"
log = json.load(open(log_p)) if log_p.exists() else []
n_hand = a["tools"].count("SubagentHandback")
if n_hand < 2:
    print(f"{jid}: re-ask not answered yet (hand-backs={n_hand})"); sys.exit(1)
for cid, text in found.items():
    if cid in data:
        before, after = len(data[cid].split()), len(text.strip().split())
        data[cid] = text.strip()
        log.append({"job": jid, "stem": j["stem"], "arm": j["arm"], "case": cid, "words_before": before, "words_after": after})
        print(f"{j['stem']}.{j['arm']} {cid}: {before} -> {after} words")
json.dump(data, open(out, "w"), indent=1, ensure_ascii=False)
json.dump(log, open(log_p, "w"), indent=1)
print("audit:", a["models"], a["tools"], "unexpected:", a["unexpected_tools"])
