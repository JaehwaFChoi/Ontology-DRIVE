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

## 1. What I would look at for each item

| Number | What it tells you |
|---|---|
| **Difficulty (p):** share answering correctly | How hard the item is for these students. Items that almost everyone gets right, or almost no one, separate few students. |
| **Discrimination:** correlation between the item (right/wrong) and the score on the *other 19* items | Whether students who do well elsewhere also tend to get this one right. Near zero means it is not measuring what the rest measure. Negative is a warning: wrong key, ambiguous wording or a different skill. |
| **Share choosing each option** | Which wrong answers attract students. An option hardly anyone picks adds nothing. |
| **Mean score on the other items, for those choosing each option** | Whether each wrong option draws weaker students. If strong students favour a "wrong" option, check the key and the wording. |
| **Curve:** share choosing each option in low to high score groups | The same information as a picture. It shows patterns a single correlation hides, such as an item that separates only the weakest students. |
| **Blanks** | Confusion, or running out of time if they pile up at the end. |

For the test as a whole, I would also look at the score distribution, the reliability, the standard error of measurement, and whether the items behave roughly as one scale.

I would not judge an item by any one number. A very easy item with modest discrimination may be worth keeping if it covers something important. As rough conventions, not laws, discrimination below about 0.2 deserves a look, and below zero needs one.

## 2. Where there is more than one way

**Discrimination.** You can compare top and bottom groups, use a point-biserial or biserial correlation, or use the slope from an item response model. I recommend the **point-biserial with the item removed from the total**. It uses all students. Leaving the item in the total inflates the result, especially with only 20 items. The biserial runs higher because it assumes a normally distributed ability behind each right/wrong answer.

**Difficulty.** Use the raw proportion, a guessing-corrected proportion, or a model-based difficulty. I recommend the **raw proportion**, with an interval. It is easy to read, and guessing corrections rest on assumptions about how students guess that are usually wrong.

**Overall framework.** Classical item analysis or item response theory (IRT). I recommend **classical** as the main analysis. A Rasch model is a reasonable extra check with 224 students. I would not rely on models that also estimate a separate slope, and especially a guessing level, for each item at this sample size.

**Reliability.** Alpha (identical to KR-20 for right/wrong items), omega, or split-half. I recommend **omega, with alpha reported beside it** because readers expect it. Omega does not assume every item relates equally strongly to the skill. Split-half depends on how you split. "Alpha if item deleted" mostly repeats the discrimination, so I would not use it as a separate vote.

**One scale or several.** A factor analysis can start from ordinary or tetrachoric correlations. I recommend **tetrachoric**, which is designed for right/wrong data and is less likely to group items merely because they are similarly hard. The estimates can be unstable with 224 students, especially for very easy or hard items.

**Items that favour a group** (differential item functioning). Mantel-Haenszel or logistic regression. I would use **logistic regression**, which can also show an advantage that differs between weaker and stronger students. Once you split 224 students, it will detect only large effects.

**One caution for your purpose.** Do not drop or keep items according to how much the teaching groups differ on them. That would tilt the comparison. An item that favours one teaching group at the same total score may be showing exactly what that teaching did. Decide which items stay without looking at the group comparison, ideally using separate pilot data.

## 3. What these numbers cannot tell you

- **Whether an item measures graph reading.** It could depend on vocabulary, arithmetic or knowledge of the topic and still have good statistics. That takes reading the items against a list of the skills you intend to test.
- **Why students chose an option.** Asking a few students to think aloud would show that.
- **Whether the key is right.** The numbers can raise suspicion but cannot settle it.
- **Whether an item can detect the effect of teaching.** High discrimination among students is a different property. Evidence would come from results before and after teaching.
- **Whether a teaching method caused a group difference.** That depends on how students or classes were assigned. Students in the same class are also not independent, so 224 students may carry much less information about teaching than the number suggests.
- **How the items would behave elsewhere.** The results describe these students, and after teaching they may differ from before. Small differences between items may also be chance.

## What I need to know

1. Do you have the answer key, and how many options does each item have?
2. Is this a trial run, after which you can revise the test, or is it the data for the comparison itself?
3. Had the different teaching already happened when students took the test?
4. How many groups and classes are there, and how were students assigned? Do you know each student's grade and class?
5. Was there a time limit, and how are blanks recorded?
6. Can you share the item texts, and are some meant to test different sub-skills?

Question 2 matters most: it determines whether you can safely change the test on the strength of these results.
