---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Take the other side. I believe this about my study:

  "Feedback makes students better at reading graphs than usual teaching does."

  About the study: 240 students in grades 9 to 11 were assigned at random, one by one, to three ways of teaching, 80 to each: usual teaching, practice items, and practice items with feedback. This comparison leaves out the group with practice items without feedback. The posttest had 20 items about reading graphs, one point each. 6 students with usual teaching and 4 with practice items and feedback were absent from it. Students with practice items worked on multiple-choice items made from the same item models as the items of the posttest, in class time; students with feedback saw after each item whether they were right and why. Students with usual teaching had the usual lessons on graphs without these items. The posttest came right after the unit. For each student the file also holds a pretest with the same kinds of items, the minutes spent practicing with graphs during the unit, a follow-up test some weeks later, and answers to eight statements about confidence.

  What the code printed:

  groups in the file: feedback, practice, usual
  group 1: usual
  group 2: feedback
  n 1: 74
  n 2: 76
  missing 1: 6
  missing 2: 4
  mean 1: 11.2568
  mean 2: 14.0395
  sd 1: 4.2782
  sd 2: 3.45038
  difference (2 - 1): 2.78272
  95% lower: 1.52611
  95% upper: 4.03932
  Welch t: 4.37811
  Welch df: 140.064
  Welch p: 2.32632e-05
  pooled t: 4.39058
  pooled df: 148
  pooled p: 2.13984e-05
  Levene F: 5.2004
  Levene p: 0.0240097
  Cohen's d: 0.717042

  Give me the strongest other explanations of the same numbers. For each one:

  1. say in one or two sentences how it would produce these numbers;
  2. say what in the study or the output speaks for it and what speaks against it;
  3. name something that I can check in the data I have, or say that these data can't settle it.

  Put first the one that would change my conclusion most. Leave out explanations that the way the study was done rules out, and name them in one line at the end with the reason. Do not invent facts about the study.
files: none; everything is in the request
---

The case against your sentence: the output shows that students given **practice items with feedback** scored higher than students with usual teaching (14.04 vs 11.26 out of 20, difference 2.78, 95% CI 1.53 to 4.04). It does not show that the **feedback** did it, or that what improved is graph reading in general. In order of how much each would change your conclusion:

**1. The practice did it, and the feedback added little or nothing**
- **How:** Working through items in class could raise scores by itself, and your comparison changes practice and feedback at the same time.
- **For:** Nothing in this output separates the two. **Against:** Nothing in it either. Explanations of why an answer is right could well add something, but this comparison doesn't test that.
- **Check:** Compare the feedback group with the practice-only group on the posttest, with a confidence interval. You have these data. If practice-only sits near 14, your sentence fails as worded; if it sits near 11, this explanation does. An interval that includes both zero and a worthwhile gain would leave it open.

**2. Students got better at these items, not at reading graphs**
- **How:** The practice items and posttest items came from the same item models, so students could learn how those questions and their answer options work.
- **For:** The overlap is built into the study, and usual teaching had no such items. **Against:** All students took a pretest with the same kinds of items, though one exposure is much less than repeated practice.
- **Check:** These data can't settle it. You would need graph-reading tasks built differently, such as open responses or new item models. A follow-up with the same kinds of items would not help with this.

**3. The feedback group simply spent more time on graphs**
- **How:** If practice added to graph time, or kept students on task more than usual lessons did, time alone could produce some or all of the gap.
- **For:** The practice took a form that usual teaching didn't have. **Against:** It happened in class time, so it may have replaced other graph work rather than adding to it.
- **Check:** Compare minutes by group. Similar minutes would weaken this, provided they cover comparable graph work in both groups. If minutes differ, adjusting for them won't cleanly fix it, because minutes are themselves a result of the assignment.

**4. Something else differed in how the groups were taught or tested**
- **How:** A different teacher, more attention, or the novelty of the items could raise effort and scores.
- **For:** Your description doesn't say who taught each group or whether conditions were otherwise alike. **Against:** Random assignment of students doesn't address this, but I have no evidence that any such difference occurred.
- **Check:** The data you list can't settle it. The confidence statements may hint at a difference in attitude, but not at its cause. Your study records might show who taught whom.

**5. The gain is short-lived**
- **How:** A test right after the unit can reward what is freshly rehearsed, without lasting learning.
- **For:** The posttest came immediately. **Against:** Nothing in the output either way.
- **Check:** Compare the same two groups on the follow-up, and see how many are missing from it in each.

**6. The feedback group was stronger to begin with, by luck**
- **How:** Random assignment can still produce unequal groups.
- **For:** The output shows no pretest comparison. **Against:** A chance gap this large on the posttest would be very unusual (Welch p = 0.000023).
- **Check:** Compare pretest means, then estimate the posttest difference adjusting for pretest.

**Not explanations of the gap**
- **Absences:** Even if all 6 absent usual-teaching students had scored 20 and all 4 absent feedback students 0, the feedback group would still be ahead by about 1.4 points. Absence could change the size of the difference, but not its direction.
- **Unequal spread:** Levene's p = 0.024 points to different SDs, but the Welch test allows for that and agrees with the pooled test.

**Ruled out by the design:** self-selection and pre-existing class differences (students were assigned individually at random), and ordinary maturation or outside events as systematic causes (both groups went through the same period, assuming the unit ran concurrently).

**What I would claim now:** "Practice items with feedback led to higher scores than usual teaching on an immediate test of graph items made from the same models." Run check 1 before giving feedback any of the credit.
