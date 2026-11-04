#!/bin/bash
# prints the judge job ids that have not handed back yet
cd "$(dirname "$0")"
python3 -I - <<'PY'
import json, pathlib
jobs=json.load(open('jobs.json')); done=json.load(open('jobs_done.json'))
base=pathlib.Path('/root/.claude/projects/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/subagents')
pend=[]
for k,v in jobs.items():
    if v['kind']!='judge' or k in done: continue
    t=base/f'agent-{k}.jsonl'
    txt=t.read_text(errors='ignore') if t.exists() else ''
    if '"name":"SubagentHandback","input"' not in txt: pend.append(k)
print(' '.join(pend))
PY
