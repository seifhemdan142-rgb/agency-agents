#!/usr/bin/env python3
"""trim.py — build the 'trimmed' arm: the agent body minus role/persona framing.

Rule (pre-registered, mechanical, identical for every agent):
  1. drop YAML frontmatter (the kit's persona_body does this for the full arm too);
  2. drop the H1 title line;
  3. drop everything between the H1 and the first H2 (the "You are X…" intro);
  4. drop every H2 section whose normalised heading contains one of the
     PERSONA_KEYS below;
  5. keep every other section verbatim.
Writes variants/<stem>.full.md, variants/<stem>.trimmed.md and variants/trim_log.json.
"""
import json
import re
import sys
from pathlib import Path

PERSONA_KEYS = ("identity", "personality", "communication style",
                "learning & memory", "learning and memory")


def frontmatter_stripped(text):
    m = re.match(r"^---\s*\n.*?\n---\s*\n", text, re.S)
    return text[m.end():].strip() if m else text.strip()


def norm(heading):
    h = re.sub(r"[^\w&/ ]+", " ", heading)
    return re.sub(r"\s+", " ", h).strip().lower()


def trim(body):
    lines = body.splitlines()
    # locate H1 and H2 headings (ignore headings inside fenced code blocks)
    in_code = False
    marks = []  # (line_index, level, heading_text)
    for i, ln in enumerate(lines):
        if ln.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = re.match(r"^(#{1,2})\s+(.*)$", ln)
        if m:
            marks.append((i, len(m.group(1)), m.group(2).strip()))
    removed = []
    keep = [True] * len(lines)
    h1s = [m for m in marks if m[1] == 1]
    h2s = [m for m in marks if m[1] == 2]
    if h1s:
        h1 = h1s[0][0]
        keep[h1] = False
        removed.append({"what": "H1 title", "text": lines[h1]})
        first_h2 = h2s[0][0] if h2s else len(lines)
        intro = [i for i in range(h1 + 1, first_h2)]
        if any(lines[i].strip() for i in intro):
            removed.append({"what": "intro before first H2",
                            "words": sum(len(lines[i].split()) for i in intro)})
        for i in intro:
            keep[i] = False
    # sections: each H2 runs until the next H2 (or an H1, or the end)
    bounds = [m[0] for m in marks if m[1] in (1, 2)] + [len(lines)]
    for (start, level, heading) in marks:
        if level != 2:
            continue
        end = min(b for b in bounds if b > start)
        n = norm(heading)
        if any(k in n for k in PERSONA_KEYS):
            removed.append({"what": "H2 section", "heading": heading,
                            "words": sum(len(lines[i].split()) for i in range(start, end))})
            for i in range(start, end):
                keep[i] = False
    out = [ln for ln, k in zip(lines, keep) if k]
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"
    return text, removed


def main(repo, sample_json, out_dir):
    repo, out_dir = Path(repo), Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    log = {}
    for a in json.load(open(sample_json))["sample"]:
        src = (repo / a["path"]).read_text(encoding="utf-8")
        full = frontmatter_stripped(src)
        trimmed, removed = trim(full)
        (out_dir / f"{a['stem']}.full.md").write_text(full + "\n", encoding="utf-8")
        (out_dir / f"{a['stem']}.trimmed.md").write_text(trimmed, encoding="utf-8")
        log[a["stem"]] = {"full_words": len(full.split()), "trimmed_words": len(trimmed.split()),
                          "removed": removed}
        print(f"{a['stem']:55s} {log[a['stem']]['full_words']:5d} -> {log[a['stem']]['trimmed_words']:5d} words"
              f"  ({len(removed)} parts removed)")
    json.dump(log, open(out_dir / "trim_log.json", "w"), indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:4])
