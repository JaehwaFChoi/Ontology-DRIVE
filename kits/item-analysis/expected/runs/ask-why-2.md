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

Nothing has been calculated. One point affects everything below: **decide which items to keep without looking at which teaching group did better.** Dropping or keeping items according to the group differences would bias the comparison the test is meant to make.

## 1. The numbers to look at for each item

| Number | What it tells you |
|---|---|
| **Difficulty**: proportion correct | How hard the item was for these students. Near 0 or 1, it can barely separate anyone. |
| **Discrimination**: correlation between the item and the score on the other 19 | Whether students who do better on the rest of the test also tend to get this item right. Near zero means it measures something else or mostly noise. Negative suggests a wrong key, a second defensible answer or a misleading wording. |
| **Proportion choosing each option** | Which wrong answers attract students. An option that almost nobody picks (a common cutoff is under 5%) adds little. |
| **Mean score on the other items, by option chosen** | Whether each wrong answer attracts weaker students, as it should. If those choosing a wrong option score as high as those choosing the key, or higher, read the item again. |
| **Proportion blank** | Possible confusion, or running out of time if blanks pile up at the end. |

A plot for each item, showing the proportion choosing each option in low, middle and high scorers, displays most of this at once.

For the test as a whole, I would add score reliability and a check of whether the 20 items measure mainly one thing. If reading graphs splits into distinct skills, an item can look weak only because it belongs to the smaller one.

Treat cutoffs such as "discrimination below 0.2" as prompts to reread an item, not as verdicts. With 224 students, these values are only moderately precise, so items near a cutoff could easily fall on either side in another sample.

## 2. Where there is more than one way

**Discrimination.**
- *Corrected item-total correlation* (the item left out of the total): **recommended**. It uses every student, and the item does not inflate its own value.
- *Uncorrected item-total correlation*: too high, noticeably so with only 20 items.
- *Biserial correlation*: assumes a normally distributed ability behind the right/wrong answer, and runs higher than the point-biserial, especially for very easy or hard items. Published cutoffs for one do not carry over to the other.
- *Upper minus lower group (often top and bottom 27%)*: easy to explain, but discards the middle students.

**Measurement model.**
- *Classical item analysis* (the table above): **recommended**. It is transparent and adequate for 224 students.
- *Rasch (1PL)*: feasible at this size, and useful if you want to link different test forms. It assumes all items discriminate equally, so it is not the tool for finding which discriminate poorly.
- *2PL*: possible, but the estimates may be unstable. *3PL* (adds guessing): I would not fit it with so few students.

**Reliability.** Cronbach's alpha (KR-20 for right/wrong items) is familiar, but assumes every item reflects the underlying skill equally strongly. I would report **omega** from a one-factor model for categorical items, with alpha beside it for readers who expect it. "Alpha if item deleted" mostly repeats the discrimination information, so I would not select items by it.

**Dimensionality.** **Recommended:** factor analysis suited to right/wrong data (tetrachoric correlations or an item factor model). Ordinary correlations can produce spurious factors that only group items by difficulty.

**Blanks.** They can be scored wrong or treated as missing. I would **score them wrong** if students had enough time, and report how many there were. If many ran out of time, the late items need separate treatment.

**Guessing.** A correction formula penalizes wrong answers on an assumption of random guessing that the option data often contradict. I would **use number correct**, unless students were told wrong answers would be penalized.

**Fairness between groups (differential item functioning, DIF).** This asks whether students with the same overall score, in different groups, have different chances on an item. Logistic regression or Mantel-Haenszel would do; I lean to logistic regression because it can also detect a gap that differs between low and high scorers. With 224 split into groups, only large effects are likely to show. For teaching groups, DIF may be exactly what the teaching produced, so it is **not by itself a reason to remove an item**.

## 3. What these numbers cannot tell you

- **Whether an item measures graph reading.** It may depend on reading load or subject knowledge and still have good statistics. That needs a reading of the items, ideally by another teacher, and a few students thinking aloud.
- **Why students chose an option.** The pattern suggests a misconception; it does not establish one.
- **Whether the key is right.** A negative discrimination raises the question, but someone has to check the item.
- **Whether an item can detect the effect of teaching.** An item that only one group was taught to handle may show weak discrimination and still be valuable. One administration cannot show how much students learned.
- **Whether a teaching method caused a difference.** That depends on how students came to be in each group. If each method was used with only one or two classes, method is hard to separate from class and teacher.
- **How the items will behave elsewhere.** Difficulty and discrimination depend on who took the test. Mixing grades 9 to 11 can itself raise discrimination.

## What I need to know

1. Was the test given before teaching, after it, or both?
2. How many teaching groups and classes are there, and how were students assigned to them?
3. Can you still revise the test and give it again, or must these same data serve for the comparison? In the second case I would set the rules for removing items in advance and report the group comparison both with and without the removed ones.
4. Are blanks distinguished from wrong answers, and was there a time limit?
5. Can you share the items and the key? Is this your own test or a published one? Changing a published test weakens comparison with its earlier results.
