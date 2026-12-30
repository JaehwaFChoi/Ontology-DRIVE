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

The other side: your numbers show that **practice with feedback** beat usual teaching on **this test**. They don't yet show that feedback did it, or that students became better at reading graphs in general. The explanations are ordered by how much they would change your sentence.

## 1. The practice did it, not the feedback

**How:** Working through the items could by itself raise scores by 2.8 points, with feedback adding little or nothing.

**For:** The feedback group differs from usual teaching in two ways, the items and the feedback, and your output compares only those two groups. **Against:** Nothing in the output, either way.

**Check:** Compare feedback with practice without feedback on the posttest, and look at the difference and its confidence interval. If practice alone scores about as high as feedback, your sentence loses its subject. If feedback is clearly higher, you have evidence that adding feedback to practice helps. A non-significant difference with a wide interval would settle neither.

## 2. They learned this kind of item, not graph reading

**How:** Practice items came from the same item models as the posttest items, so students could learn what these questions ask and how to answer them, without reading other graphs any better.

**For:** The shared item models, and a test given right after the unit. **Against:** Nothing in what you've shown. Random assignment does not help here.

**Check:** These data can't settle it if all the tests use the same kinds of items. The follow-up can show whether the gap lasts, but not whether it carries over to different tasks, unless its items differ from the practiced ones. That would take a test with other graphs and question formats.

## 3. They spent more time on graphs

**How:** If the items added graph practice beyond what usual lessons gave, almost any extra work with graphs might have produced the gain.

**For:** Usual teaching had no such items, and nothing you describe holds time equal. **Against:** The items were done in class time, so they may have replaced other work rather than added to it.

**Check:** Compare minutes practicing with graphs across all three groups. Similar minutes would weaken this explanation. More minutes with feedback would leave it open, and adjusting for minutes would not cleanly fix it, because the minutes are themselves a result of the group a student was put in.

## 4. The groups differed in effort or conditions

**How:** Students who got the new items may have tried harder on a familiar-looking posttest, or students with usual teaching may have tried less because they missed out.

**For:** The groups knew, or could probably tell, that they were working differently. **Against:** You report nothing that shows a difference in effort.

**Check:** These data probably can't settle it. Blank answers on the posttest, if recorded item by item, would be a rough clue. The confidence answers don't measure effort. Also check your records for whether group went along with teacher, room or testing session; you haven't said.

## 5. The feedback group started ahead by luck

**How:** Random assignment can still put somewhat stronger graph readers in one group.

**For:** Nothing so far. **Against:** Assignment was random, and the p-value (about 0.00002) already allows for chance differences of this kind.

**Check:** Compare pretest means, then estimate the posttest difference adjusted for pretest.

## Absences

The 6 and 4 missing students can't account for the whole gap. Even if all six absent usual-teaching students had scored 20 and all four absent feedback students 0, feedback would still be ahead by about 1.4 points (13.34 against 11.91). That bound is about the difference in means, not its statistical significance.

**Ruled out by the design:** self-selection and systematic differences in ability, grade or class (students were assigned at random one by one), and ordinary maturation or regression to the mean (these should affect both randomized groups alike).

**What you can say now:** "Practice items with feedback led to higher scores than usual teaching on an immediate test made from the same item models." Run the check in 1 first.
