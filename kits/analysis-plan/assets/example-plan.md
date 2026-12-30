# Analysis plan of the graph-reading study (simulated)

Written before the first lesson.

1. **Question.** Do students in grades 9 to 11 who learn to read graphs with practice items and feedback score higher on the posttest than students with usual teaching?
2. **Main analysis.** One comparison: the posttest of usual teaching against practice items with feedback. Difference of two means with Welch's test (entry `analyses/two-means`), significance level .05, two sides.
3. **What will be reported.** Both means and standard deviations, the difference with its 95% interval, the test, Cohen's d.
4. **Who is counted.** Every student who was assigned to one of the two groups and took the posttest, in the group to which the student was assigned, however much the student practiced.
5. **Missing values.** A student without a posttest is left out of the main analysis. The number is reported for each group. No score is filled in.
6. **Number of people.** 80 students assigned to each group. 64 with a score are enough to notice a difference of 2 points with a chance of 80%, if the standard deviation is 4; we expect to lose one in five.
7. **Checks of the conditions.** A graph of the scores in each group. If a few scores are far away from the others, the rank test is reported beside the main analysis and does not replace it.
8. **Other analyses.** All three groups together; the pretest, posttest and follow-up of the same students; the share of students who pass; posttest and practice minutes. Everything else is exploratory.

## Changes after this date

| Date | What was changed | Why | Had we seen results? |
|---|---|---|---|
| | none | | |
