#!/usr/bin/env python3
"""collect.py — harvest finished sub-agent jobs listed in jobs.json (answers or verdicts), with the read audit."""
import json, os, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
TASKS = Path("/tmp/claude-0/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/tasks")
jobs = json.load(open(HERE / "jobs.json"))
done = json.load(open(HERE / "jobs_done.json")) if (HERE / "jobs_done.json").exists() else {}
prefix = {a["stem"]: a["prefix"] for a in json.load(open(HERE / "sample.json"))["sample"]}
only = sys.argv[1:]  # optional job ids
for jid, j in jobs.items():
    if jid in done or (only and jid not in only):
        continue
    f = TASKS / f"{jid}.output"
    if not f.exists() or '"name":"SubagentHandback","input"' not in open(f, encoding="utf-8", errors="ignore").read():
        print(f"{jid} ({j.get('stem', j.get('packet'))} {j.get('arm', j.get('judge'))}): not finished")
        continue
    env = dict(os.environ)
    if j["kind"] == "answer":
        ids = ",".join(f"{prefix[j['stem']]}-{i}" for i in range(1, 6))
        out = HERE / "answers" / f"{j['stem']}.{j['arm']}.json"
        env["ALLOW_READ"] = f"prompts/{j['stem']}.{j['arm']}.md"
        r = subprocess.run([sys.executable, "-I", str(HERE / "harvest.py"), "answers", str(f), str(out), ids], env=env, capture_output=True, text=True)
    else:
        out = HERE.parent / f"2026-11-04-neutral-{j['pairing']}" / "verdicts" / j["judge"] / f"{j['packet']}.json"
        env["ALLOW_READ"] = f"2026-11-04-neutral-{j['pairing']}/packets/{j['packet']}.md"
        r = subprocess.run([sys.executable, "-I", str(HERE / "harvest.py"), "json", str(f), str(out)], env=env, capture_output=True, text=True)
    line = (r.stdout + r.stderr).strip()
    print(f"{jid}: {line}")
    if r.returncode == 0 and "unexpected=[]" in line:
        done[jid] = {**j, "audit": line}
    else:
        print("   !! not marked done (harvest error or audit failure)")
json.dump(done, open(HERE / "jobs_done.json", "w"), indent=1)
