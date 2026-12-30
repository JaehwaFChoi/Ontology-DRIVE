# Runs of the prompts

Each prompt was sent five times on 2026-12-30 to claude-sonnet-5-6 in Claude Code: a fresh agent each time, which saw only the request and the files named and could run Python. All answers were kept and read, none was left out. Another model or another day can give other answers.

| Prompt | Tried with | What was checked | Result |
|---|---|---|---|
| `explain-code.md` | the Python script and its output for `pretest` | the change that each answer proposes was made and run | 5 of 5 foretold every printed line |
| `read-error.md` | the message for a file that lies in another folder than the one Python looks in | the first reason named, the checking script, the repair | 5 of 5 right |

The checking scripts in the answers to `read-error.md` use `__file__`. A notebook such as Colab does not have it, and the script stops there with a NameError. The line "I run it in" was added to the prompt after these runs.
