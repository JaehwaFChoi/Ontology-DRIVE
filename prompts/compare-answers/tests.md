# How the request did

`find-difference.md` ran five times on 2026-12-30 with claude-sonnet-5-6, each time in a new conversation. `runs/` keeps every answer. We gave it two real outputs for `study.csv`: a *t* test in R that leaves absent students out, and a script in Python that first fills every empty cell with 0. Two things hide the difference. Both print 80 people in each group, because R's `length` counts empty cells too, and the two programs also have different defaults for the test.

**Passed 5 of 5.** Every answer stopped at the right place, the people, quoted the line `df = df.fillna(0)`, and was not misled by the matching 80 and 80. Every answer named something to run that would show whether it is right; we ran the counts, and they are 76 and 74, as predicted. All five worked out from the printed means alone that 4 and 6 students had been absent, and said that this was inferred.

**Not followed by all:** the request says not to call an answer right before the check. Three of the five went on to say which answer to use, two of them "if the check holds" and one for the question as worded. Their advice was right here. Run the check all the same.
