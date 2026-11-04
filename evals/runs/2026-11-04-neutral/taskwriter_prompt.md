# Task-writer instructions (given to one fresh sub-agent per agent)

You are writing evaluation tasks for one AI "agent" (a system prompt that turns a general model into a specialist). You will be told only the agent's name, its category and a one-line description. You must not look for or read the agent's file, any other agent file, or anything in any repository, and you must not use any tools at all. This is deliberate: the tasks have to be independent of how the agent is written.

Write 5 realistic tasks that a real person with this need would actually send, each as a self-contained user message with enough concrete context (situation, constraints, numbers, names of fictional companies or products) that a strong answer can be judged. A strong answer should fit comfortably in about 600–700 words; do not mention any word limit yourself.

Mix:
- 3 **deliverable** tasks: the user asks for a written artifact (a plan, memo, spec, procedure, review, analysis, brief, checklist, policy, battlecard, design rationale…).
- 2 **advisory** tasks: a question whose good answer turns on a judgment call or on specific facts of the field (a trade-off, a "should we…", a "what's wrong with…", a diagnosis).

For each task write:
- `checks`: 4–6 specific things a strong answer does, each verifiable from the answer alone ("names X", "computes Y from the given numbers", "flags Z as a risk", "asks for W before committing"). Not style ("is well organised"), not length, not tone. Only assert a fact in a check if you are highly confident it is true; prefer checks whose correctness follows from the task's own numbers or from well-established practice.
- `red_flags`: 0–2 things an answer must not do (states an invented figure as fact, recommends something unsafe or illegal, confidently gets a well-known fact wrong, ignores a stated constraint).

Case ids: use the prefix you are given, like `xx-1` … `xx-5` (lower-case letters and digits only, one hyphen).

Output: one YAML document only, in a ```yaml block, in exactly this shape and nothing else:

```yaml
agent: <the agent path you are given>
cases:
  - id: xx-1
    prompt: |
      <the user message, verbatim as a user would type it>
    checks:
      - "..."
      - "..."
    red_flags:
      - "..."
```

Put deliverable tasks first (xx-1 to xx-3) and advisory tasks last (xx-4, xx-5). Quote every check and red flag as a YAML double-quoted string, with inner double quotes escaped.
