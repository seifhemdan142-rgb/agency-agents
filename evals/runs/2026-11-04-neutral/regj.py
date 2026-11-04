#!/usr/bin/env python3
"""regj.py ID PAIRING PACKET JUDGE [ID PAIRING PACKET JUDGE ...] — register launched judge sub-agents in jobs.json."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
jobs = json.load(open(HERE / "jobs.json"))
args = sys.argv[1:]
for i in range(0, len(args), 4):
    jid, pairing, packet, judge = args[i:i+4]
    jobs[jid] = {"kind": "judge", "pairing": pairing, "packet": packet, "judge": judge, "wave": 3}
json.dump(jobs, open(HERE / "jobs.json", "w"), indent=1)
print(f"registered {len(args)//4} judge jobs")
