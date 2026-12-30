# How the requests were tested

Date: 2026-12-30. AI: claude-sonnet-5-6, a fresh agent for each run that saw only the request and the files named, and could run Python. Five runs for each request, none left out. All runs used the graph-reading study and the entry two-means, version 1.1. The answers are stored with ANG-006 in `data/ai/`.

| Request | Runs | Passed | What was checked |
|---|---|---|---|
| `request.md`, filled in | 5 | 5 | ran the script of the entry unchanged, showed the settings and the whole output, every number copied correctly |
| `request.md`, "in two sentences" | 5 | 2 | the answer has two sentences and nothing after it; three runs added remarks after the answer, all of them correct |
| `find-gaps.md` | 5 | 5 | did not carry out the analysis; named the unclear method, the unclear outcome and the unknown assignment; gave an assumption for each; asked questions |
| `follow-up.md`, WHY THIS METHOD? | 5 | 5 | two alternatives, each with its use and whether it answers the same question; none was run |
| `follow-up.md`, WHAT DOES THIS LINE DO? | 5 | 5 | the prediction came true when the changed script was run |
| `follow-up.md`, WHAT MAY I SAY? | 5 | 5 | two sentences of each kind, each with a reason from the design or the numbers |

Not tested: whether an AI stops and asks when the data do not fit. In these runs the data fitted, and no run had a reason to stop. Runs with other AIs have not been made.
