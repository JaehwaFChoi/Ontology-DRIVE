# How the requests did

Five runs each on 2026-12-30 with claude-sonnet-5-6, each in a new conversation. `runs/` keeps every answer. Five runs are one AI asked five times.

In three of the four requests, the AI got the key with one wrong letter (q7: C and not D) and was not told about it.

**`ask-why.md`: passed 5 of 5.** Every run named the numbers that this entry prints, the choices behind them and what they can't tell. All warned against choosing items by looking at how the groups of the study did on them. Four preferred omega to alpha, with alpha beside it; one preferred alpha.

**`run-entry.md`: passed 5 of 5.** Every run changed only the two settings for the key and gave the tested output line by line. All pointed to the key of q7 without being asked, and none changed it. They had two hints: the last printed line, and the expected results in `all-in-one.md`, which belong to the same study. With your data there is no second hint.

**`explain-code.md`: passed 5 of 5.** Every run explained the steps correctly and proposed one change. We made the changes, and the predicted lines came out.

**`compare-interpretations.md`: passed 5 of 5.** The text we sent had three mistakes on purpose. Every run read the right key of q7 from the graph and corrected the sentences on q17 and q20. The items and their graphs were part of the request; without them, an AI can only guess why an item behaves as it does.
