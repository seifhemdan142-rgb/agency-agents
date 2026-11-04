#!/bin/bash
# collect every judge job that has handed back but is not yet in jobs_done.json
cd "$(dirname "$0")"
ready=$(python3 -I - <<'PY'
import json, pathlib
jobs=json.load(open('jobs.json')); done=json.load(open('jobs_done.json'))
base=pathlib.Path('/root/.claude/projects/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/subagents')
out=[]
for k,v in jobs.items():
    if v['kind']!='judge' or k in done: continue
    t=base/f'agent-{k}.jsonl'
    if t.exists() and '"name":"SubagentHandback","input"' in t.read_text(errors='ignore'): out.append(k)
print(' '.join(out))
PY
)
if [ -n "$ready" ]; then python3 -I collect.py $ready; fi
echo "still pending: $(./pending_judges.sh | wc -w)"
