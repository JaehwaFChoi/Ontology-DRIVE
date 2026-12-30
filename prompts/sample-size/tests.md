# Runs of the prompts

Each prompt was sent five times on 2026-12-30 to claude-sonnet-5-6 in Claude Code: a fresh agent each time, which saw only the request and the files named and could run Python. All answers were kept and read, none was left out. Another model or another day can give other answers.

| Prompt | Tried with | What was checked | Result |
|---|---|---|---|
| `ask-why.md` | the example: 0 to 20 points, standard deviation 4, about 250 students within reach | no difference named, no number of people calculated, what matters most | 5 of 5 right |
| `run-entry.md` | the settings of the example | every printed line against `answers.csv`, the lines changed | 5 of 5 equal; 5 of 5 changed nothing |

The settings of the example are those in the script, so these runs do not show whether an AI changes settings rightly.
