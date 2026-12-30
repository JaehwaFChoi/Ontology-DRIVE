# How the requests did

Each request ran five times on 2026-12-30 with claude-sonnet-5-6, each time in a new conversation, on the output of `two-means` for `study.csv`. `runs/` keeps every answer.

**`sort-statements.md`: passed 5 of 5.** We gave it eight statements: three results, one interpretation, three guesses and one that is wrong. All five answers sorted all eight as we had. Two pointed out that a sentence about the interval stands at the border between result and interpretation.

Statement 7 said that every student with feedback scored higher than every student with usual teaching. We had expected the answer "the standard deviations suggest that this is wrong". All five gave a proof instead: with these means and standard deviations on a test from 0 to 20, some student with usual teaching must have 13 or more, and some student with feedback 12 or fewer. We checked this, and it is right.

All five also showed that the absent students can't turn the result around: give 20 points to the six who were absent from usual teaching and 0 to the four who were absent from feedback, and the second group is still ahead by about 1.4 points. This is right as well (1.43).

**`other-side.md`: passed 5 of 5.** We asked for arguments against "Feedback makes students better at reading graphs than usual teaching does." All five put the same two explanations first: the practice and not the feedback may have made the difference, and the students may have learned these kinds of items and not graph reading in general, because practice and test came from the same item models. All five named what can be checked in the file (the group with practice alone) and what can't (reading of other graphs). All warned against adjusting for the minutes of practice, because the minutes came after the students were assigned. None invented a fact about the study.
