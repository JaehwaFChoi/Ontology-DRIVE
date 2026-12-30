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

Nothing is calculated below. One point shapes the rest: these numbers can flag an item for a closer look, but whether it "works" is decided by reading it.

## 1. What to look at for each item

| Number | What it tells you |
|---|---|
| **Proportion correct** (difficulty) | How hard the item was for these students. Near 1 or near chance, it separates students poorly. |
| **Discrimination** | Whether students who do well on the other items also tend to get this one right. Near zero means it adds little to the score. Negative suggests a wrong key, an ambiguity or a different skill. |
| **Proportion choosing each option** | Which wrong answers attract students and which are dead (almost nobody picks them). |
| **Rest score of those choosing each option** | Who is drawn to each option. A wrong option that attracts strong students is a warning sign. |
| **Blanks, by item position** | Whether students skipped the item or ran out of time. |
| **Reliability without the item** | Whether the total score is more or less consistent without it. It largely repeats what discrimination says, so I would not decide on it. |
| **Differential item functioning (DIF)** | Whether students of equal overall score, but from different groups (grade, gender, language background), have different chances of success. |

The "rest score" is the total on the other 19 items.

For the test as a whole, I would also look at the score distribution, the reliability, the standard error of measurement, and whether the items behave as one skill or several.

## 2. Where there is a choice

**Discrimination**
- The options are the upper-group minus lower-group difference, the item-total correlation with or without the item, the biserial correlation, and the slope in an item response model.
- **I recommend the point-biserial correlation with the rest score.** Leaving the item in the total inflates the correlation, noticeably so with only 20 items. The upper-lower difference is easy to explain but usually ignores the middle students. The biserial assumes a normally distributed trait behind each right/wrong answer.

**Difficulty**
- The options are the proportion correct, a proportion adjusted for guessing, and a difficulty parameter from an item response model.
- **I recommend the plain proportion correct**, also shown by grade. A guessing adjustment assumes that students who don't know the answer pick at random, and your distractor data will probably show that they don't.

**Overall approach**
- The options are classical item statistics, the Rasch model, or models with more parameters (2PL, 3PL).
- **I recommend classical statistics first, with Rasch as an optional check** on item fit and on how well item difficulties match student levels. 224 students is modest: workable for Rasch, shaky for 2PL, and too few for 3PL.

**Reliability**
- The options are KR-20 (the same as Cronbach's alpha for right/wrong items), omega, and split-half.
- **I recommend KR-20 with a confidence interval**, because it is widely understood, and omega beside it if the items load unevenly. Neither shows that the test measures only one thing, so that needs a separate factor analysis suited to right/wrong data.

**DIF**
- The options are Mantel-Haenszel, logistic regression, and methods based on item response models.
- **I recommend Mantel-Haenszel**, with logistic regression if you suspect the gap differs between weak and strong students. With groups of about a hundred or fewer, only large DIF is likely to show.

**Blanks**
- They can count as wrong or as missing.
- **I recommend counting skipped items as wrong for scoring**, but reporting them separately. If many blanks cluster at the end, look at those items again both ways, since time pressure distorts their statistics.

## 3. What the numbers cannot tell you

- **Whether an item measures graph reading.** It could discriminate well because it tests reading comprehension, arithmetic or knowledge of the topic in the graph.
- **Why students chose an option.** A popular distractor may reflect a misconception or confusing wording. Asking a few students to think aloud would help separate these.
- **Whether the set covers what you care about.** Dropping every weak item can remove a whole kind of graph or skill.
- **Whether an item can detect the effect of teaching.** Discrimination describes differences between students at one time. An item almost everyone gets right after good teaching may look poor and still matter.
- **Whether a group difference is bias or learning.** This matters most for your purpose. If an item favors one teaching group, that may be exactly what the teaching achieved. Removing it could erase the effect you want to measure.
- **Whether one teaching method is better.** That depends on the study design. If each class got one method, method is mixed up with teacher and class.
- **How the items will behave elsewhere.** The values belong to students like these, and with 224 they are still imprecise. Treat cut-offs such as "discrimination below 0.2" as rules of thumb, not tests.

## What I need to know

1. **Had these students already been taught in the different ways when they took the test?** And are they the students you will compare? If so, choosing items on the same data that you then use for the comparison can tilt the result, so item decisions should be made without looking at which method each item favors.
2. Can you still revise or replace items, or only keep and drop them?
3. Do you have the answer key, and each student's grade, class and teaching method?
4. Were the items written to cover distinct skills, and were any distractors aimed at particular misconceptions?
5. How many options does each item have, was there a time limit, and are blanks recorded?
