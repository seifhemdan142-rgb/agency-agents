#!/usr/bin/env python3
"""reg.py ID STEM ARM [ID STEM ARM ...] — register launched answerers and pop them from the launch queue."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
jobs = json.load(open(HERE / "jobs.json")); q = json.load(open(HERE / "launch_queue.json"))
args = sys.argv[1:]
for i in range(0, len(args), 3):
    jid, stem, arm = args[i:i+3]
    jobs[jid] = {"kind": "answer", "stem": stem, "arm": arm, "wave": 3}
    q = [e for e in q if not (e[0] == stem and e[1] == arm)]
json.dump(jobs, open(HERE / "jobs.json", "w"), indent=1); json.dump(q, open(HERE / "launch_queue.json", "w"), indent=1)
print(f"registered {len(args)//3}; {len(q)} left in queue")
