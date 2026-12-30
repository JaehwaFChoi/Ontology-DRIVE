---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  I have the answers of 224 students in grades 9 to 11 to a test of 20 multiple-choice items about reading graphs. For each person and item I know which option was chosen. The score will be used to compare groups of students who were taught in different ways.

  I want to find out which items work and which do not.

  Before any calculation, tell me:

  1. Which numbers would you look at for each item, and what does each one tell me?
  2. Where are there several ways to calculate the same thing? Say which one you recommend, and why.
  3. What can these numbers not tell me?

  Do not calculate anything. If you need to know more, ask me.
files: none
---

## 1. Numbers to look at for each item

| Number | What it tells you |
|---|---|
| **Proportion correct** (difficulty) | How easy the item was for these students. Near 0 or 1, it can separate only a few students from the rest. |
| **Corrected item-total correlation** (discrimination) | Whether students who do well on the other 19 items also tend to get this one right. Near zero means it adds little to the score. Negative suggests a wrong key, a misleading wording or a different skill. |
| **Share choosing each option** | Which wrong answers attract students, and which hardly anyone picks. |
| **Each option by score level** (low, middle, high on the other items) | The most informative view. The correct option should rise with score and each wrong one should fall. A wrong option that draws strong students points to ambiguity or a second defensible answer. |
| **Share leaving it blank** | Confusion, or running out of time if blanks pile up at the end. |

For the test as a whole, I would also look at the spread of scores, reliability, the standard error of measurement, and whether the items behave like one skill or several.

Because you will compare groups, a further check is **differential item functioning (DIF)**: whether students with similar scores on the rest of the test, but from different groups, have different chances on an item.

## 2. Where there is a choice of method

**Discrimination**
- The choices are a point-biserial correlation with the total including the item, the same with the item removed, a biserial correlation, or the difference between top and bottom groups.
- **I recommend the point-biserial with the item removed.** Including the item inflates the value, noticeably so with only 20 items. The biserial assumes a normal trait behind each right/wrong answer and runs higher. The top-bottom difference leaves out the middle students.

**Classical statistics or item response theory (IRT)**
- **I recommend classical statistics as the main analysis.** They are transparent and adequate for screening items with 224 students.
- A Rasch model is a reasonable supplement. I would be wary of two- and especially three-parameter models, whose estimates tend to be unstable at this sample size.

**Reliability**
- Alpha (the same as KR-20 for right/wrong items) or omega.
- **I recommend omega, with alpha alongside** because readers expect it. Alpha assumes every item reflects the skill equally strongly. Neither one shows that the test measures only one thing.

**One skill or several**
- Factor analysis of ordinary correlations, or of tetrachoric correlations.
- **I recommend tetrachoric, with a method suited to right/wrong data.** Ordinary correlations can produce apparent factors that only reflect differences in difficulty.

**Score groups for the option analysis**
- **I recommend thirds.** Finer groups become too thin once split across the options.

**Blanks**
- Count them as wrong, or as missing.
- **I recommend wrong for the score, while reporting them separately.** If many students did not reach the last items, this needs another look.

**DIF**
- Mantel-Haenszel, logistic regression or IRT methods.
- **I recommend Mantel-Haenszel or logistic regression, as a screen only.** Once 224 students are split into groups, only large differences are likely to show.

Cut-offs such as "discrimination below 0.2" or "option chosen by under 5%" are conventions. I would use them to pick items to reread, not to delete automatically.

## 3. What the numbers cannot tell you

- **Whether an item measures graph reading.** It may depend on vocabulary, arithmetic or knowledge of the topic. That takes reading the item, ideally with a few students thinking aloud.
- **Why a student chose an option.** A popular wrong answer may reflect a misconception, a guess or a misread question.
- **Whether the key is right.** They can raise suspicion, but someone has to judge the content.
- **How the item would behave elsewhere.** Difficulty and discrimination belong to these students, at this time, after whatever teaching they had.
- **Whether an item responds to teaching.** One round of testing cannot show this. An item everyone gets right after good teaching looks useless for discrimination, yet may show that the teaching worked.
- **Whether teaching caused a group difference.** That depends on how students came to be in the groups.
- **Whether DIF means an item is unfair.** If one group was taught exactly that kind of graph, the difference may be the effect you want to measure.

One caution: decide which items to keep **without looking at which ones favour a particular teaching method**. Otherwise the choice of items can create or hide the result.

## What I need to know

1. Have the students already been taught in the different ways, or is this a trial of the test before that?
2. Who was in which group: whole classes or individual students, and assigned at random or not? Whole classes affect how the groups should be compared.
3. Do you have the answer key, and can I see the items? Do several items share one graph?
4. Are blanks recorded, and was there a time limit?
5. Should there be one overall score, or separate scores for different kinds of graph reading?

When you are ready for the calculations, send the data with the key and each student's grade and group.
