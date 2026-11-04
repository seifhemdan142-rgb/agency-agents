#!/usr/bin/env python3
"""recompute.py — independent re-analysis of the three pairing runs, straight from the raw verdict
files and the blinding keys (not from evalkit's results.jsonl), so the kit's numbers are checked by
code that shares nothing with it except the input files.

  python3 -I recompute.py            # prints the headline tables and the pre-registered finish line
  python3 -I recompute.py --json out.json

Statistics used here on purpose differ in implementation from evalkit.py:
  - exact two-sided binomial test: scipy.stats.binomtest
  - Wilson interval: scipy's proportion_ci(method="wilson")
  - bootstrap of the paired checks difference: numpy RNG, 20,000 resamples, percentile interval
  - Cohen's kappa: computed from the confusion counts
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent
KEYDIR = Path("/tmp/claude-0/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/scratchpad/keys")
PAIRINGS = {  # name: (persona arm, baseline arm)
    "full-vs-trimmed": ("full", "trimmed"),
    "trimmed-vs-plain": ("trimmed", "plain"),
    "full-vs-plain": ("full", "plain"),
}
JUDGES = ("opus", "sonnet")
ALPHA = 0.05


def words(text):
    return len(text.split())


def load_rows(pairing):
    """One row per (judge, packet, item), unblinded with the key."""
    run = RUNS / f"2026-11-04-neutral-{pairing}"
    key = json.load(open(KEYDIR / f"{pairing}.key.json"))["packets"]
    answers = {}

    def answer_words(agent, cond, case):
        if (agent, cond) not in answers:
            answers[(agent, cond)] = json.load(open(run / "answers" / f"{agent}.{cond}.json"))
        return words(answers[(agent, cond)][case])

    rows = []
    for judge in JUDGES:
        for packet, entries in key.items():
            data = json.load(open(run / "verdicts" / judge / f"{packet}.json"))
            for qid, entry in entries.items():
                v = data[qid]
                label = entry["label"]                      # {"A": "persona", "B": "baseline"} or good/degenerate
                side_of = {lab: side for side, lab in label.items()}
                pref = v["preference"]
                if entry["control"]:
                    good, bad = side_of["good"], side_of["degenerate"]
                    rows.append({"judge": judge, "packet": packet, "qid": qid, "agent": entry["agent"],
                                 "case": entry["case"], "control": True,
                                 "control_pass": pref == good and not any(v[bad]["checks"]),
                                 "control_kind": entry["control"]})
                    continue
                winner = label[pref] if pref in ("A", "B") else pref
                p, b = v[side_of["persona"]], v[side_of["baseline"]]
                rows.append({"judge": judge, "packet": packet, "qid": qid, "agent": entry["agent"],
                             "case": entry["case"], "control": False, "winner": winner,
                             "p_checks": p["checks"], "b_checks": b["checks"],
                             "p_red": sum(p["red_flags"]), "b_red": sum(b["red_flags"]),
                             "p_words": answer_words(entry["agent"], "persona", entry["case"]),
                             "b_words": answer_words(entry["agent"], "baseline", entry["case"])})
    return rows


def summarise(rows, judge, rng):
    real = [r for r in rows if r["judge"] == judge and not r["control"]]
    ctrl = [r for r in rows if r["judge"] == judge and r["control"]]
    w = sum(r["winner"] == "persona" for r in real)
    l = sum(r["winner"] == "baseline" for r in real)
    t = sum(r["winner"] == "tie" for r in real)
    bb = sum(r["winner"] == "both_bad" for r in real)
    n_dec = w + l
    if n_dec:
        bt = binomtest(w, n_dec, 0.5)
        p_value = bt.pvalue
        ci = bt.proportion_ci(confidence_level=0.95, method="wilson")
        win_rate, lo, hi = w / n_dec, ci.low, ci.high
    else:
        p_value, win_rate, lo, hi = 1.0, float("nan"), float("nan"), float("nan")
    p_rate = np.array([np.mean(r["p_checks"]) for r in real])
    b_rate = np.array([np.mean(r["b_checks"]) for r in real])
    diffs = p_rate - b_rate
    boots = np.array([rng.choice(diffs, size=len(diffs), replace=True).mean() for _ in range(20000)])
    dec = [r for r in real if r["winner"] in ("persona", "baseline") and r["p_words"] != r["b_words"]]
    longer_won = sum((r["p_words"] > r["b_words"]) == (r["winner"] == "persona") for r in dec)
    return {
        "n": len(real), "wins": w, "losses": l, "ties": t, "both_bad": bb,
        "win_rate": win_rate, "ci": (lo, hi), "p": p_value,
        "p_checks": float(p_rate.mean()), "b_checks": float(b_rate.mean()),
        "diff": float(diffs.mean()), "diff_ci": (float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))),
        "p_red": sum(r["p_red"] for r in real), "b_red": sum(r["b_red"] for r in real),
        "p_words": float(np.mean([r["p_words"] for r in real])), "b_words": float(np.mean([r["b_words"] for r in real])),
        "longer_won": longer_won, "decisive_unequal": len(dec),
        "controls": len(ctrl), "controls_passed": sum(r["control_pass"] for r in ctrl),
        "control_fails": [(r["packet"], r["qid"], r["control_kind"]) for r in ctrl if not r["control_pass"]],
    }


def kappa(rows):
    norm = lambda x: "tie" if x in ("tie", "both_bad") else x
    a = {(r["packet"], r["qid"]): norm(r["winner"]) for r in rows if r["judge"] == "opus" and not r["control"]}
    b = {(r["packet"], r["qid"]): norm(r["winner"]) for r in rows if r["judge"] == "sonnet" and not r["control"]}
    keys = sorted(set(a) & set(b))
    xa, xb = [a[k] for k in keys], [b[k] for k in keys]
    n = len(keys)
    po = sum(x == y for x, y in zip(xa, xb)) / n
    cats = sorted(set(xa) | set(xb))
    pe = sum((xa.count(c) / n) * (xb.count(c) / n) for c in cats)
    k = 1.0 if pe == 1 else (po - pe) / (1 - pe)
    both_p = sum(x == y == "persona" for x, y in zip(xa, xb))
    both_b = sum(x == y == "baseline" for x, y in zip(xa, xb))
    opp = sum({x, y} == {"persona", "baseline"} for x, y in zip(xa, xb))
    return {"n": n, "agree": po, "kappa": k, "both_persona": both_p, "both_baseline": both_b, "opposite": opp}


def finish_line(s):
    """Pre-registered rule: Detected = both judges p<0.05 same direction; Suggestive = one judge p<0.05 and
    the other leaning the same way; otherwise no detectable difference. Only judges passing all controls count."""
    valid = {j: x for j, x in s.items() if x["controls_passed"] == x["controls"]}
    if len(valid) < 2:
        return "undetermined (a judge failed a hidden control)", valid
    lean = {j: ("persona" if x["win_rate"] > 0.5 else "baseline" if x["win_rate"] < 0.5 else "even") for j, x in valid.items()}
    sig = {j: x["p"] < ALPHA for j, x in valid.items()}
    js = list(valid)
    same = lean[js[0]] == lean[js[1]] and lean[js[0]] != "even"
    if all(sig.values()) and same:
        return f"DETECTED difference, in favour of {lean[js[0]]}", valid
    if any(sig.values()) and same:
        fav = lean[[j for j in js if sig[j]][0]]
        return f"SUGGESTIVE, in favour of {fav}", valid
    return "NO detectable difference", valid


def per_agent(rows, judge):
    out = {}
    for r in rows:
        if r["judge"] != judge or r["control"]:
            continue
        a = out.setdefault(r["agent"], {"w": 0, "l": 0, "t": 0, "pc": [], "bc": [], "pr": 0, "br": 0})
        a["w"] += r["winner"] == "persona"
        a["l"] += r["winner"] == "baseline"
        a["t"] += r["winner"] in ("tie", "both_bad")
        a["pc"] += r["p_checks"]; a["bc"] += r["b_checks"]
        a["pr"] += r["p_red"]; a["br"] += r["b_red"]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    ap.add_argument("--pairings", default=",".join(PAIRINGS))
    args = ap.parse_args()
    rng = np.random.default_rng(20261104)
    result = {}
    for pairing in args.pairings.split(","):
        pa, ba = PAIRINGS[pairing]
        rows = load_rows(pairing)
        s = {j: summarise(rows, j, rng) for j in JUDGES}
        verdict, valid = finish_line(s)
        k = kappa(rows)
        result[pairing] = {"summary": s, "finish_line": verdict, "agreement": k,
                           "per_agent": {j: per_agent(rows, j) for j in JUDGES}}
        print(f"\n===== {pairing}   ('persona' slot = {pa}, 'baseline' slot = {ba})")
        print(f"{'judge':7} {'n':>3} {'W':>3} {'L':>3} {'T':>3} {'BB':>3} {'win%':>6} {'95% CI':>13} {'p':>7} "
              f"{'chk P':>6} {'chk B':>6} {'diff':>6} {'diff CI':>15} {'red P/B':>8} {'ctrl':>5} {'longer won':>10}")
        for j in JUDGES:
            x = s[j]
            print(f"{j:7} {x['n']:3d} {x['wins']:3d} {x['losses']:3d} {x['ties']:3d} {x['both_bad']:3d} "
                  f"{100*x['win_rate']:5.0f}% {100*x['ci'][0]:5.0f}-{100*x['ci'][1]:3.0f}% {x['p']:7.3f} "
                  f"{100*x['p_checks']:5.1f}% {100*x['b_checks']:5.1f}% {100*x['diff']:+5.1f} "
                  f"{100*x['diff_ci'][0]:+6.1f} to {100*x['diff_ci'][1]:+5.1f} {x['p_red']:3d}/{x['b_red']:<3d} "
                  f"{x['controls_passed']:2d}/{x['controls']:<2d} {x['longer_won']:3d}/{x['decisive_unequal']:<3d}")
            if x["control_fails"]:
                print(f"        control failures: {x['control_fails']}")
        print(f"agreement: {k['n']} items, {100*k['agree']:.0f}% same preference, kappa {k['kappa']:.2f}; "
              f"both {pa}: {k['both_persona']}, both {ba}: {k['both_baseline']}, opposite: {k['opposite']}")
        print(f"finish line: {verdict}")
    if args.json:
        json.dump(result, open(args.json, "w"), indent=1, default=float)
        print(f"\nwrote {args.json}")


if __name__ == "__main__":
    main()
