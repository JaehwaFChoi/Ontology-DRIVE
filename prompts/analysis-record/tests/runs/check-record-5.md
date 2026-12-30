---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request
request: |
  This is the record of an analysis that I did with the help of an AI.

  **Question and plan.** Do students with feedback score higher than students with usual teaching?

  **Data.** study.csv, 150 students.

  **Code.** The two-means script in Python. I changed something so that it ran with my file.

  **AI.** Asked the AI which test to use and what the result means.

  **Chosen.** Welch's test. I left out one group.

  **Not chosen.** The AI recommended another analysis that also uses the pretest.

  **Checked.** The numbers are right.

  **Written by the AI.** Some of it.

  Read it as someone who has my data but was not there, and who wants to get the same results and understand my decisions.

  1. What could you repeat with this record alone?
  2. What would you have to ask me? Make a list, the most important first.
  3. Which decision has no reason?

  Do not fill any gap with a guess. Do not rewrite the record.
---

## 1. What I could repeat

**None of your results, for certain.** The record reports no results, so even if I ran something I would have nothing to compare it with.

I do know the question (do students with feedback score higher than students with usual teaching?), the file (study.csv, 150 students), the test (Welch's) and the starting point (a two-means script in Python). That is not enough to run your analysis, because I don't know which script, what you changed, which columns you used or which group you left out.

## 2. What I would have to ask you

Most important first:

1. **Which group did you leave out, and why?** How is it identified in the file, and did you decide this before or after seeing any results?
2. **Can you send me the script as you ran it?** If not, which script did you start from, and what did you change?
3. **Which columns and values did you use** for the score, the feedback group and the usual-teaching group?
4. **What did you get?** For each group, the number of students, mean and standard deviation; then the difference, its confidence interval, t, degrees of freedom and p.
5. **What do you conclude** about your question?
6. **What other analysis did the AI recommend, and why did you not use it?** Did you try it, and if so, what did it give?
7. **How did students end up in each group?** For example, were they randomly assigned? This affects what a difference can be taken to mean.
8. **Was anyone else removed, or any score missing?** Is 150 the number before or after leaving out the group?
9. **Was the test one-sided or two-sided?** Your question asks about "higher", but the record does not say which you ran.
10. **Why Welch's test?**
11. **What does "the numbers are right" mean?** Which numbers, checked how and against what?
12. **What did the AI write, and what did it tell you?** Which parts of the code or text are its own, what did it say about the test and the result, and which AI was it?

## 3. Which decision has no reason

There are three:

- **Leaving out a group.** The record says that you did it, not why. I would settle this one first, because it determines whose scores are in the comparison.
- **Not using the analysis with the pretest.** You record that the AI recommended it and that you did not choose it, but not why.
- **Choosing Welch's test.** You record that you asked the AI which test to use, but not what it answered or why you chose this one.

Changing the script does have a stated reason (so that it would run with your file), but the change itself is not described.
