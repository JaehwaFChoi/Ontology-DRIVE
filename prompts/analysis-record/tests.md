# How the request did

`check-record.md` ran five times on 2026-12-30 with claude-sonnet-5-6 on the poor record in `example.md`, each time in a new conversation. `runs/` keeps every answer.

**Passed 5 of 5.** We had planted seven gaps: which group was left out and why, what was changed in the script, which columns were used, what was asked of the AI and what it answered, why its other analysis was not chosen, how the numbers were checked, and what the AI wrote. Every answer asked about all seven, put the group that was left out first, and named the decisions without a reason. None filled a gap with a guess.

All five also asked for something that we had not planted: the record names no result, so a repeat could not be compared with anything. The form closes this gap: its part *Code* asks for everything the code printed.
