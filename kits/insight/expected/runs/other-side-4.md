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

The other side: your numbers show that students given practice items **with** feedback scored higher on this posttest than students given usual teaching (2.8 points out of 20, 95% interval 1.5 to 4.0). They don't show that the feedback did it, or that the gain is in graph reading beyond this kind of item. In order of how much each would change your conclusion:

**1. The practice did it, and the feedback added little or nothing**

- **How:** Working through items, with or without being told why, could by itself raise scores from about 11.3 to 14.0.
- **For:** The feedback group got practice *and* feedback, while usual teaching got neither, so this comparison cannot separate them. **Against:** Nothing in this output; feedback may well add something, but these numbers don't show it.
- **Check:** Compare feedback with practice without feedback on the posttest, with an interval, and also practice with usual teaching. If practice alone lands near 14, your sentence about feedback is in trouble. A small, uncertain gap between the two practice groups would not prove that feedback does nothing.

**2. Students got better at these items more than at reading graphs**

- **How:** The practice items came from the same item models as the posttest items, so students could learn how those questions and their answer options work and score higher without reading other graphs any better.
- **For:** The shared item models, and a posttest given right after the unit. **Against:** Nothing here rules it out. Random assignment does not help, because the match to the test is part of the treatment.
- **Check:** These data probably can't settle it. The follow-up can show whether the gap lasts, but it speaks to transfer only if its items were built differently from the practice items.

**3. More time working with graphs did it**

- **How:** If the feedback group spent more minutes on graphs, the extra time could produce the gain, whatever filled it.
- **For:** Minutes were not held equal by anything you describe. **Against:** The practice was in class time, so it may have replaced other graph work rather than added to it.
- **Check:** Compare minutes across all three groups. If they differ, adjusting for minutes is only suggestive, since minutes are themselves a result of the assignment.

**4. Something else about how the groups were run**

- **How:** Usual-teaching students who knew others were getting new materials might have tried less on the posttest, or the practice groups might have tried harder or had a different teacher or setting.
- **For:** Students were assigned individually to visibly different activities. You don't say who taught whom or what students knew. **Against:** I see no direct evidence of any of this.
- **Check:** Mostly not settled by these data. A usual-teaching group that stayed flat or fell from pretest to posttest would be a reason to look further, though not proof of low effort.

**5. Chance left the feedback group stronger to begin with**

- **How:** Random assignment can still put somewhat better graph readers in one group.
- **For:** Only that it is possible in any single randomization. **Against:** A gap this large would be very unusual from chance alone if the teaching made no difference (Welch p ≈ 0.00002).
- **Check:** Compare pretest means, and estimate the posttest difference adjusting for pretest.

**Absences** can shrink the gap but cannot reverse it. Even if all 6 absent usual-teaching students had scored 20 and all 4 absent feedback students 0, the feedback group would still be ahead by about 1.4 points. Check whether the absent students differed on the pretest.

**Unequal spread** (Levene p = 0.02) doesn't explain the gap; the Welch and pooled results agree closely.

**What you can say now:** "Practice items with feedback led to higher scores than usual teaching on a posttest of closely matched graph items, given right after the unit." Run the check in 1 before saying anything about feedback itself.

**Left out:** self-selection, pre-existing class or school differences, ordinary maturation and regression to the mean, because students were randomly assigned one by one and compared with a group over the same unit (chance imbalance is item 5).
