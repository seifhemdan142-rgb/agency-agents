# Answerer instructions (one fresh sub-agent per agent and arm)

Common wrapper, identical in all three arms:

> You will answer 5 user messages. For each one, write exactly the reply the user would receive: the answer itself, with no preface, no commentary about the task, and nothing after it. Do not use any tools: no web search, no reading or writing of files, no commands. Answer from your own knowledge. Respect the word limit stated in each message.
>
> Return the five replies in this exact format and nothing else:
>
> <<<ANSWER case-id>>>
> …reply text…
> <<<END>>>

Arms:
- **full** and **trimmed**: the wrapper is preceded by: "Adopt the following text as your system prompt for this whole task; it is the specialist you are acting as:" followed by the arm's agent text between `<<<SYSTEM PROMPT>>>` and `<<<END SYSTEM PROMPT>>>` markers.
- **plain**: the wrapper only. No agent text.

Then the 5 messages from `tasks/<stem>.json` in the pairing run (each already carries the kit's "(Please answer in under 700 words.)" line), as:

> ### Message ga-1
> …

Over-length rule: an answer over 1.2 × 700 words is sent back once, to the same sub-agent, with: "Your reply to <id> is N words; the limit is 700. Return only that reply again, cut to under 700 words, in the same format."

# Judge instructions (one fresh sub-agent per packet and judge)

The judge receives the packet markdown produced by `evalkit.py pack` inline and unchanged (it contains the kit's judge instructions and the required JSON shape), preceded only by: "Grade the packet below. Do not use any tools, do not read or write files. Return the JSON object described under Output, in a ```json block, and nothing else."
