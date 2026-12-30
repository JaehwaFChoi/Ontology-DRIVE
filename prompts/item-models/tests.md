# How the requests did

Five runs each on 2026-12-30 with claude-sonnet-5-6, each in a new conversation. `runs/` keeps every answer. Five runs are one AI asked five times.

**`write-model.md`: passed 5 of 5.** The item was about two bars, 24 and 8. Every run gave a stem with gaps, a table of parts, rules, combinations to leave out with reasons, and one example that is right. No run wrote a list of items. All five saw that 8 in our item can come from two mistakes. What it doesn't do for you: the runs differ in what they leave out, and each has rules of taste among the necessary ones. Decide which you want.

**`explain-code.md`: passed 5 of 5.** The script was `make_items`, version 1.0. Every run explained the steps correctly and proposed a change of `min_gap`. We made the changes, and all predicted lines came out. The AI had rebuilt our heights from the output and tried the change itself, which not every AI can do. One run also found a real fault in the script; see `assets/decisions.md`.
