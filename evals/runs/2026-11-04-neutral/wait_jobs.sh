#!/bin/bash
# usage: wait_jobs.sh ID...   — blocks until every listed sub-agent has made its hand-back call
D=/root/.claude/projects/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/subagents
while :; do n=0; for id in "$@"; do [ -f $D/agent-$id.jsonl ] && grep -q '"name":"SubagentHandback","input"' $D/agent-$id.jsonl && n=$((n+1)); done; [ $n -ge $# ] && break; sleep 20; done; echo "all $# done"
