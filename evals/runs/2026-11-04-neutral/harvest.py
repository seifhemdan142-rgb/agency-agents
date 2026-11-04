#!/usr/bin/env python3
"""harvest.py — pull a sub-agent's final hand-back out of its JSONL transcript and audit its tool use.

  python3 harvest.py info  <transcript.jsonl>            # model, usage, tools used
  python3 harvest.py yaml  <transcript.jsonl> <out_dir>  # task-writer: write cases-neutral/<stem>.yaml
  python3 harvest.py answers <transcript.jsonl> <out.json> <id1,id2,...>   # answerer: <<<ANSWER id>>> blocks
  python3 harvest.py json  <transcript.jsonl> <out.json>  # judge: the ```json block

Prints a one-line audit: model | tools used | tokens. Any tool other than SubagentHandback is flagged.
The transcript itself is never printed.
"""
import json
import re
import sys
from pathlib import Path


def load(path):
    recs = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            recs.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return recs


def audit(recs):
    tools, models, usage = [], set(), {"in": 0, "cache_read": 0, "cache_create": 0, "out": 0}
    reads = []
    handback = None
    for r in recs:
        m = r.get("message") or {}
        if r.get("type") == "assistant" or m.get("role") == "assistant":
            if m.get("model"):
                models.add(m["model"])
            u = m.get("usage") or {}
            usage["in"] += u.get("input_tokens", 0) or 0
            usage["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
            usage["cache_create"] += u.get("cache_creation_input_tokens", 0) or 0
            usage["out"] += u.get("output_tokens", 0) or 0
            for b in m.get("content") or []:
                if isinstance(b, dict) and b.get("type") == "tool_use":
                    tools.append(b.get("name"))
                    if b.get("name") == "Read":
                        reads.append(str((b.get("input") or {}).get("file_path")))
                    if b.get("name") == "SubagentHandback":
                        inp = b.get("input") or {}
                        handback = inp.get("message") or inp.get("text") or handback
        wti = r.get("wireToolInputs") or {}
        for v in wti.values():
            if isinstance(v, dict) and v.get("message") and handback is None:
                handback = v["message"]
    if handback is None:
        # fall back: last assistant text block
        for r in reversed(recs):
            m = r.get("message") or {}
            if m.get("role") == "assistant":
                texts = [b.get("text") for b in m.get("content") or [] if isinstance(b, dict) and b.get("type") == "text"]
                if texts:
                    handback = "\n".join(t for t in texts if t)
                    break
    import os
    allowed = [a for a in os.environ.get("ALLOW_READ", "").split(",") if a]
    bad = [t for t in tools if t not in ("SubagentHandback", "Read")]
    bad += [f"Read:{r}" for r in reads if allowed and not any(r.endswith(a) or r == a for a in allowed)]
    if not allowed:
        bad += [f"Read:{r}" for r in reads]
    return {"models": sorted(models), "tools": tools, "reads": reads, "unexpected_tools": bad, "usage": usage, "handback": handback}


def block(text, lang):
    m = re.search(r"```" + lang + r"\s*\n(.*?)\n```", text or "", re.S)
    if not m:
        m = re.search(r"```\s*\n(.*?)\n```", text or "", re.S)
    return m.group(1) if m else None


def main():
    cmd, path = sys.argv[1], sys.argv[2]
    a = audit(load(path))
    line = f"model={','.join(a['models']) or '?'} tools={len(a['tools'])} reads={len(a['reads'])} unexpected={a['unexpected_tools']} " \
           f"in={a['usage']['in']} cache_read={a['usage']['cache_read']} out={a['usage']['out']}"
    if cmd == "info":
        print(line)
        return
    hb = a["handback"] or ""
    if cmd == "yaml":
        y = block(hb, "yaml")
        if not y:
            print("NO YAML BLOCK |", line)
            sys.exit(1)
        m = re.search(r"(?m)^agent:\s*(\S+)", y)
        stem = Path(m.group(1)).stem if m else "unknown"
        out = Path(sys.argv[3]) / f"{stem}.yaml"
        out.write_text(y.rstrip() + "\n", encoding="utf-8")
        print(f"{stem} -> {out} |", line)
    elif cmd == "answers":
        out, ids = Path(sys.argv[3]), sys.argv[4].split(",")
        found = dict(re.findall(r"<<<ANSWER\s+([a-z0-9]+-[a-z0-9]+)>>>\s*\n(.*?)\n\s*<<<END>{2,3}", hb, re.S))
        missing = [i for i in ids if i not in found]
        data = {i: found.get(i, "").strip() for i in ids}
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
        wc = {i: len(data[i].split()) for i in ids}
        print(f"{out.name}: words={wc} missing={missing} |", line)
        if missing:
            sys.exit(2)
    elif cmd == "json":
        j = block(hb, "json")
        if not j:
            print("NO JSON BLOCK |", line)
            sys.exit(1)
        data = json.loads(j)
        out = Path(sys.argv[3])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(data, indent=1), encoding="utf-8")
        print(f"{out.name}: items={len(data)} |", line)


if __name__ == "__main__":
    main()
