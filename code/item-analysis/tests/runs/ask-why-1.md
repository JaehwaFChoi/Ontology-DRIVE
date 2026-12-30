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

## 1. What to look at for each item

| Number | What it tells you |
|---|---|
| **Difficulty**: proportion correct | How hard the item was for these students. Near 0 or 1, it can hardly separate them. |
| **Discrimination**: correlation between the item and the score on the other 19 | Whether students who do better on the rest of the test also tend to get this item right. Near zero means it adds little to the score. Negative suggests a wrong key, a misleading item or a different skill. |
| **Proportion choosing each option** | Which wrong answers attract students. An option almost nobody picks is doing no work. |
| **Mean rest score of those choosing each option** | Whether a wrong option draws weaker students, as it should. If it draws stronger ones, check for ambiguity or a second defensible answer. |
| **Proportion leaving it blank** | Possible confusion or, for items near the end, lack of time. |

For the test as a whole, I would add the score distribution, the reliability and the standard error of measurement (how far one student's score might move by chance).

## 2. Where there is a choice

**Difficulty:** proportion correct, or a difficulty parameter from item response theory (IRT). I recommend the **proportion**. It is easy to read and enough for judging items on one test form.

**Discrimination:**
- *Upper group minus lower group* is simple, but usually ignores the middle students.
- *Item-total correlation* uses everyone, but is inflated if the total includes the item itself.
- *Corrected item-rest correlation* removes that inflation.
- *Biserial correlation* assumes a normally distributed ability behind each right or wrong answer, and runs higher.
- *IRT slope* needs a model, and its estimates can be unstable with 224 students.

I recommend the **corrected item-rest correlation**.

**Classical analysis or IRT:** start with **classical**. A Rasch model is feasible at this size and could be a useful check, but it assumes all items discriminate equally. I would not rely on a three-parameter model with 224 students.

**Distractors:** besides mean scores, you can tabulate choices by score group. I recommend **both**, with about three groups, because a mean can hide an option that attracts mainly middle students.

**Reliability:** for right/wrong items, KR-20 and Cronbach's alpha are the same thing. Omega relaxes alpha's assumption that all items relate equally strongly to the skill. I recommend **omega, with alpha alongside** because readers expect it. "Alpha if item deleted" mostly repeats what the discrimination tells you.

**One skill or several:** factor analysis of ordinary correlations can produce spurious factors related to difficulty. I recommend methods for right/wrong data (**tetrachoric correlations or an item factor model**), read cautiously at this sample size.

Any cut-off, such as "discrimination below 0.2", is a rule of thumb. I would use it to mark items for reading, not to delete them automatically.

## 3. What the numbers cannot tell you

- **Whether an item measures graph reading.** It could depend on vocabulary or subject knowledge and still have good statistics. That takes reading the item.
- **Why students chose an option.** Asking a few students to think aloud would show that.
- **Whether an item can detect the effect of teaching.** An item that nearly everyone gets right, or that correlates weakly with the rest, might still be one that a teaching method changes.
- **Whether the score is fair across teaching groups.** You can test whether students with similar scores in different groups answer an item differently (differential item functioning). But the difference may be exactly what the teaching produced, so it is not by itself a reason to drop the item. With small groups, only large differences are likely to show.
- **Whether a teaching method caused a group difference.** That depends on how students and classes were assigned.
- **How items will behave elsewhere.** These values belong to these students at this time.

One caution for your purpose: **decide which items to keep before comparing the teaching groups**, and do not choose items by how large a group difference they produce.

## What I need to know

1. Do you have the answer key and the item texts?
2. Was the test given before the teaching, after it, or both?
3. How many teaching groups and classes are there, and how were students assigned to them?
4. Can you still revise the test for later use, or must you score this administration?
5. Are blanks recorded, and do any items share a graph? Items sharing a graph can be linked in ways that inflate reliability.
