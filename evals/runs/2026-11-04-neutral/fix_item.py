#!/usr/bin/env python3
"""fix_item.py JOBID [JOBID ...] — merge a judge's re-emitted single-item verdict (sent back because the
original had the wrong number of booleans) into its verdict file. The original item is logged in
verdict_fix_log.json next to the replacement, and the transcript is audited (only Read + hand-backs)."""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SUB = Path("/root/.claude/projects/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/subagents")
KEYDIR = Path("/tmp/claude-0/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/scratchpad/keys")
sys.path.insert(0, str(HERE))
from harvest import load, audit, block  # noqa: E402

jobs = json.load(open(HERE / "jobs.json"))
log_path = HERE / "verdict_fix_log.json"
log = json.load(open(log_path)) if log_path.exists() else []

for jid in sys.argv[1:]:
    job = jobs[jid]
    run = HERE.parent / f"2026-11-04-neutral-{job['pairing']}"
    os.environ["ALLOW_READ"] = str(run / "packets" / f"{job['packet']}.md")
    recs = load(SUB / f"agent-{jid}.jsonl")
    a = audit(recs)
    handbacks = [b.get("input", {}).get("message") for r in recs for b in ((r.get("message") or {}).get("content") or [])
                 if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") == "SubagentHandback"]
    if len(handbacks) < 2:
        print(f"{jid}: no second hand-back yet"); continue
    fix = json.loads(block(handbacks[-1], "json"))
    key = json.load(open(KEYDIR / f"{job['pairing']}.key.json"))["packets"][job["packet"]]
    vpath = run / "verdicts" / job["judge"] / f"{job['packet']}.json"
    data = json.load(open(vpath))
    for qid, v in fix.items():
        e = key[qid]
        ok = v.get("preference") in ("A", "B", "tie", "both_bad") and all(
            isinstance(v[s][f], list) and len(v[s][f]) == n and all(isinstance(x, bool) for x in v[s][f])
            for s in "AB" for f, n in (("checks", e["n_checks"]), ("red_flags", e["n_red_flags"])))
        if not ok:
            print(f"{jid}: {qid} still malformed: {json.dumps(v)[:200]}"); continue
        before = data[qid]
        log.append({"job": jid, "pairing": job["pairing"], "packet": job["packet"], "judge": job["judge"], "qid": qid,
                    "case": e["case"], "before": before, "after": v,
                    "preference_changed": before.get("preference") != v.get("preference")})
        data[qid] = v
        print(f"{jid}: {job['pairing']}/{job['judge']}/{job['packet']} {qid} ({e['case']}) replaced; "
              f"preference {before.get('preference')} -> {v.get('preference')}")
    json.dump(data, open(vpath, "w"), indent=1)
    print(f"   audit: {a['models']} {a['tools']} unexpected={a['unexpected_tools']}")
json.dump(log, open(log_path, "w"), indent=1)
