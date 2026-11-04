#!/usr/bin/env python3
"""apply_review.py — apply reviewer flags to case files (delete or rewrite checks / red flags) and log them."""
import json, sys, yaml, glob
from pathlib import Path
REPO = Path(__file__).resolve().parents[3]
CASES = REPO / "evals" / "cases-neutral"
log = {"applied": [], "skipped": []}
for rev_path in sys.argv[1:]:
    rev = json.load(open(rev_path))
    for cid, flags in rev.items():
        if cid.startswith("_"):
            log.setdefault("notes", []).append({"file": rev_path, "note": flags}); continue
        # find the case file holding cid
        hit = None
        for f in CASES.glob("*.yaml"):
            d = yaml.safe_load(open(f, encoding="utf-8"))
            for c in d["cases"]:
                if c["id"] == cid:
                    hit = (f, d, c); break
            if hit: break
        if not hit:
            log["skipped"].append({"case": cid, "why": "not found"}); continue
        f, d, c = hit
        for field in ("checks", "red_flags"):
            items = sorted(flags.get(field, []), key=lambda x: -x["n"])  # delete from the end
            for it in items:
                n = it["n"]; lst = c.get(field, [])
                if not (1 <= n <= len(lst)):
                    log["skipped"].append({"case": cid, "field": field, "n": n, "why": "index out of range"}); continue
                old = lst[n - 1]
                if it["action"] == "delete":
                    lst.pop(n - 1)
                elif it["action"] == "rewrite" and it.get("rewrite"):
                    lst[n - 1] = it["rewrite"]
                else:
                    log["skipped"].append({"case": cid, "field": field, "n": n, "why": "no rewrite text"}); continue
                log["applied"].append({"case": cid, "field": field, "n": n, "action": it["action"], "old": old,
                                       "new": it.get("rewrite"), "problem": it.get("problem")})
        if not c["checks"]:
            log["skipped"].append({"case": cid, "why": "would leave zero checks; restored"}); 
        f.write_text(yaml.safe_dump(d, sort_keys=False, allow_unicode=True, width=1000), encoding="utf-8")
json.dump(log, open(Path(__file__).resolve().parent / "task_review.json", "w"), indent=1, ensure_ascii=False)
print(f"applied {len(log['applied'])}, skipped {len(log['skipped'])}")
for a in log["applied"]:
    print(f"  {a['case']} {a['field']}[{a['n']}] {a['action']}: {a['problem'][:110]}")
