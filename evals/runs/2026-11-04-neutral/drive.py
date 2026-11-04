#!/usr/bin/env python3
"""drive.py — orchestration for the three-arm neutral run (see PREREGISTRATION.md).

  python3 drive.py prepare           # three pairing runs + answerer prompt files
  python3 drive.py place             # copy shared answers into each pairing run as persona/baseline
  python3 drive.py pack NAME STEMS   # build packet NAME (comma-separated stems) in all three pairings
  python3 drive.py status            # what answers / verdicts exist
  python3 drive.py score             # score all three pairings (key kept outside the repo)

Arms: full, trimmed, plain. Pairings (persona slot first, baseline slot second):
  full-vs-trimmed, trimmed-vs-plain, full-vs-plain
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent            # evals/runs/2026-11-04-neutral
REPO = HERE.parents[2]
KIT = REPO / "evals" / "evalkit.py"
CASES = "evals/cases-neutral"
WORD_LIMIT = 700
KEYDIR = Path("/tmp/claude-0/-home-claude/e2e83807-9a95-5953-8139-9c4258a1140a/scratchpad/keys")
PAIRINGS = {  # name: (persona arm, baseline arm, seed)
    "full-vs-trimmed": ("full", "trimmed", 20261104),
    "trimmed-vs-plain": ("trimmed", "plain", 20261105),
    "full-vs-plain": ("full", "plain", 20261106),
}
ARMS = ("full", "trimmed", "plain")

WRAPPER = """You will answer 5 user messages. For each one, write exactly the reply the user would receive: the answer itself, with no preface, no commentary about the task, and nothing after it. Do not use any tools beyond the single Read of this file: no web search, no reading or writing of other files, no commands. Answer from your own knowledge. Respect the word limit stated in each message.

Return the five replies in your final message in this exact format and nothing else:

<<<ANSWER case-id>>>
...reply text...
<<<END>>>
"""


def run_dir(p):
    return REPO / "evals" / "runs" / f"2026-11-04-neutral-{p}"


def kit(*args):
    subprocess.run([sys.executable, "-I", str(KIT), *args], check=True, cwd=REPO)


def sample():
    return json.load(open(HERE / "sample.json"))["sample"]


def prepare():
    for p, (_, _, seed) in PAIRINGS.items():
        kit("prepare", "--run", str(run_dir(p)), "--cases", CASES, "--word-limit", str(WORD_LIMIT),
            "--seed", str(seed), "--note", f"three-arm neutral run, pairing {p}; see runs/2026-11-04-neutral/PREREGISTRATION.md")
    tasks_dir = run_dir("full-vs-trimmed") / "tasks"
    out = HERE / "prompts"
    out.mkdir(exist_ok=True)
    for a in sample():
        stem = a["stem"]
        tasks = json.load(open(tasks_dir / f"{stem}.json"))["cases"]
        msgs = "\n\n".join(f"### Message {c['id']}\n\n{c['message']}" for c in tasks)
        for arm in ARMS:
            parts = []
            if arm in ("full", "trimmed"):
                body = (HERE / "variants" / f"{stem}.{arm}.md").read_text(encoding="utf-8").strip()
                parts.append("Adopt the following text as your system prompt for this whole task; it is the specialist you are acting as:\n\n"
                             f"<<<SYSTEM PROMPT>>>\n{body}\n<<<END SYSTEM PROMPT>>>\n")
            parts.append(WRAPPER)
            parts.append("## The 5 user messages\n\n" + msgs + "\n")
            (out / f"{stem}.{arm}.md").write_text("\n".join(parts), encoding="utf-8")
    print(f"prepared {len(PAIRINGS)} pairing runs and {len(sample()) * len(ARMS)} prompt files in {out}")


def place():
    src = HERE / "answers"
    n = 0
    for p, (pa, ba, _) in PAIRINGS.items():
        dst = run_dir(p) / "answers"
        dst.mkdir(exist_ok=True)
        for a in sample():
            for arm, cond in ((pa, "persona"), (ba, "baseline")):
                f = src / f"{a['stem']}.{arm}.json"
                if f.exists():
                    shutil.copy(f, dst / f"{a['stem']}.{cond}.json")
                    n += 1
    print(f"placed {n} answer files")


def pack(name, stems):
    KEYDIR.mkdir(parents=True, exist_ok=True)
    for p in PAIRINGS:
        kit("pack", "--run", str(run_dir(p)), "--name", name, "--agents", stems,
            "--key", str(KEYDIR / f"{p}.key.json"))


def status():
    for arm in ARMS:
        have = sorted(f.name for f in (HERE / "answers").glob(f"*.{arm}.json")) if (HERE / "answers").exists() else []
        print(f"{arm}: {len(have)} answer files")
    for p in PAIRINGS:
        vd = run_dir(p) / "verdicts"
        if vd.exists():
            for j in sorted(vd.iterdir()):
                print(f"{p} verdicts/{j.name}: {sorted(f.stem for f in j.glob('*.json'))}")


def score():
    for p in PAIRINGS:
        print(f"===== {p}")
        kit("score", "--run", str(run_dir(p)), "--key", str(KEYDIR / f"{p}.key.json"))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "prepare":
        prepare()
    elif cmd == "place":
        place()
    elif cmd == "pack":
        pack(sys.argv[2], sys.argv[3])
    elif cmd == "status":
        status()
    elif cmd == "score":
        score()
