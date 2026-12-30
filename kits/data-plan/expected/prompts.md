# Runs of the prompts

Each prompt was sent five times on 2026-12-30 to claude-sonnet-5-6 in Claude Code: a fresh agent each time, which saw only the request and the files named and could run Python. All answers were kept and read, none was left out. Another model or another day can give other answers.

| Prompt | Tried with | What was checked | Result |
|---|---|---|---|
| `draft-codebook.md` | the 17 column names of the example study and three facts about them | ASK in every cell that was not told | 4 of 5 guessed nothing; 1 of 5 filled in the row `grade` from its name, and said so |
