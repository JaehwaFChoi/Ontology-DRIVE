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

The case against you: these numbers show that **practice with feedback, as a whole package**, beat usual teaching on this posttest (14.04 vs 11.26, a difference of 2.78 points out of 20, 95% interval 1.53 to 4.04). They don't show that feedback did it, or that students became better at reading graphs in general. Here are the rival explanations, the most damaging first.

### 1. The practice did it, and the feedback added little or nothing

**How:** Working through the items in class could raise scores by itself. Practice with feedback would then beat usual teaching even if nobody read a word of the feedback.

**For:** The two groups you compare differ in both the items and the feedback, so the output can't separate them.
**Against:** Nothing in the printed output. Feedback that explains why an answer is right could well add something, but this comparison doesn't test it.

**Check:** You have the group that answers this. Compare practice with feedback against practice without it on the posttest, and report the difference with its interval, not only p. Compare practice without feedback against usual teaching too. If practice alone scores close to practice with feedback, your sentence should credit practice. A non-significant difference alone would not show that feedback does nothing.

### 2. Students got better at these items more than at reading graphs

**How:** The practice items came from the same item models as the posttest items. Students could learn the question forms, the typical wrong options and the solution routine for each model, and feedback could teach these especially well.

**For:** The match between practice and test is built in, and usual teaching did not include these items.
**Against:** Learning to solve a family of graph items may well be part of reading graphs. All groups also took a pretest with the same kinds of items, though one exposure is much less than repeated practice.

**Check:** These data probably can't settle it, unless the posttest has some items that do not come from the practiced models. The follow-up can show whether the gap lasts, but if it uses the same item models it says nothing about transfer. You would need a graph-reading measure built independently of the practice items.

### 3. More time on graphs

**How:** If the item practice added graph time, or replaced less focused activity, the gain could come from the extra time, not from anything special about feedback.

**For:** The file records minutes of graph practice, and reading explanations takes time.
**Against:** The items were done in class time, so they may have replaced other graph work instead of adding to it. The output says nothing either way.

**Check:** Compare the minutes across all three groups. Similar minutes would weaken this explanation, provided they count comparable activity in each group. Adding minutes as a covariate would not settle it: minutes are a result of the assigned condition and may also reflect effort or ability.

### 4. Something else that came with the condition

**How:** A new activity with instant responses may raise interest or effort, including on a posttest that looks just like it. Differences in who ran the sessions, or in which room, would also travel with the condition.

**For:** Random assignment of students does not make the delivery of the three conditions equal. The posttest came right after the unit, when such effects would be freshest.
**Against:** You have told me nothing that shows delivery differed.

**Check:** The confidence statements and the follow-up can give hints, but neither isolates effort or novelty. Higher confidence could just as well result from doing better. Unless the file records teacher, room or session, these data can't settle it.

### 5. The absent students

**How:** If weaker students were missing more from the feedback group, or stronger ones from usual teaching, the gap would look larger than it is.

**For:** 6 were absent with usual teaching and 4 with feedback, and absence may not be random.
**Against:** The numbers are small. I filled in the most unfavorable scores possible (20 for all 6 absent usual students, 0 for all 4 absent feedback students). The difference shrinks to 1.42 but keeps its direction, with an interval of about -0.02 to 2.87 (Welch p = 0.054). So only a near-extreme pattern would remove the statistical support.

**Check:** Compare the pretest scores of absent and present students within each group.

### 6. Chance, including an uneven draw at the start

**How:** Randomization can by luck put stronger students in one group.

**For:** Random assignment does not guarantee equal groups.
**Against:** Welch p = 0.000023, and the pooled test agrees. The unequal spreads (Levene p = 0.024) don't change the result. This is the weakest rival.

**Check:** Compare pretest means, and estimate the difference again with the pretest as a covariate.

**Left out:** self-selection or placement of stronger students into feedback (assignment was random, student by student), and ordinary growth or practice from taking the pretest as the source of the gap (both apply to all groups alike, assuming they were tested on the same schedule).

**What I would claim now:** "In this study, practice items with feedback led to higher scores than usual teaching on an immediate test of graph items built from the practiced item models." To say anything about feedback itself, run the comparison in point 1 first.
