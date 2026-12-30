---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Here is a multiple-choice item that works:

  The item is about a bar graph with two bars. Tuesday is 24, Friday is 8. The vertical axis shows the number of visitors from 0 to 50, with a number every 10 and a light line every 2.

  The graph shows the number of visitors at a zoo on two days. How many more visitors were there on Tuesday than on Friday?

  A) 16 (right)
  B) 8
  C) 32
  D) 24

  I want to make many items like it with code. Do not write any items. Write the item model:

  1. The stem, with a name in curly brackets for each part that changes.
  2. A table of these parts: what may be put in, and what must stay as it is.
  3. A rule that gives the right answer from the changing parts.
  4. For each wrong option, the mistake a person makes, and a rule that gives the option from the same parts.
  5. The combinations that must be left out, each with the reason. Think of options that become equal, values that can't be read from the material, and answers that look odd beside the others.

  Then work through one example by hand: choose values, and show the right answer and each wrong option from your rules.
files: none
---

**One thing to fix before generating many items.** With the options built as in your item, the right answer is always the **second smallest** number: half the difference < difference < taller bar < sum. A student could learn that without reading the graph. The model below therefore has three option sets, which put the right answer in different places.

## 1. Stem

> The graph shows the number of visitors at **{place}** on two days. How many more visitors were there on **{day_more}** than on **{day_fewer}**?

Graph: a bar for **{day_more}** with height **{a}** and a bar for **{day_fewer}** with height **{b}**.

## 2. Parts

| Part | What may be put in | What must stay |
|---|---|---|
| {place} | a zoo, a museum, a library, an aquarium, a park | A place that has "visitors" |
| {day_more}, {day_fewer} | Two different days, Monday to Sunday | Bars run left to right in week order, so the taller bar may be on either side |
| {a} | Even whole number up to 50 | Taller bar |
| {b} | Even whole number from 2 | Shorter bar |
| Graph | Only the heights and day labels change | Two bars; axis 0 to 50; a number every 10; a light line every 2; no values printed on the bars |
| Question | Nothing | Asks "how many more", with the larger day named first |

## 3. Right answer

**d = a − b**

## 4. Wrong options

| Code | Mistake | Rule |
|---|---|---|
| H (half) | Counts the light lines between the tops of the bars and takes each as 1, not 2 | d ÷ 2 |
| F (fewer) | Reads only the shorter bar | b |
| S (sum) | Adds when the question asks for a comparison | a + b |
| T (taller) | Reads only the taller bar | a |

In your item, B = 8 is both H (16 ÷ 2) and F (Friday's value), so a student who picks it could have made either mistake.

Each item uses one of these sets. Use the three equally often.

| Set | Wrong options | Extra condition | Right answer is |
|---|---|---|---|
| 1 | H, S, T | a + b ≤ 50 | 2nd smallest |
| 2 | F, S, T | b > d and a + b ≤ 50 | smallest |
| 3 | H, F, T | b < d | 2nd largest |

These four mistakes never make the right answer the largest number. That would need a third believable mistake that gives less than d.

Shuffle which letter holds the right answer, or list the options in numerical order and balance the position across the three sets.

## 5. Combinations to leave out

| Leave out | Applies to | Reason |
|---|---|---|
| a ≤ b | all sets | "How many more" would be zero or negative |
| a or b odd | all sets | The bar would end between lines, so the value can't be read exactly |
| a or b above 50, or b = 0 | all sets | Off the axis, or no visible bar |
| a or b a multiple of 10 | all sets | The bar ends on a numbered line, so the light lines are not tested for that bar |
| d < 8 | all sets | The bars look nearly equal and the options get very small |
| a = 2b | all sets | d = b, so reading only the shorter bar gives the right answer (in set 2 or 3, two options would also be identical) |
| d not divisible by 4 | sets 1 and 3 | H would be the only odd number among the options |
| a + b > 50 | sets 1 and 2 | The sum is beyond the top of the axis and looks out of place |
| a = 3b | set 3 | H and F would be the same number |
| b < d | set 2 | The right answer would no longer be the smallest; use set 3 |
| b > d | set 3 | The right answer would no longer be second largest; use set 2 |

With b ≥ 2 and these conditions, the four options in every set are different.

a = 3b is allowed in set 1, because F is not an option there. Your item is such a case (24 = 3 × 8). If you want every chosen option to point to only one mistake, leave it out of set 1 too.

These rules leave 35 value pairs for set 1, 10 for set 2 and 40 for set 3 (I counted these by code). Set 2 is small, so with equal use its number pairs will repeat soonest. Changing places and days gives different wording, but the arithmetic is the same.

## Worked example

Choose {place} = a museum, {day_more} = Thursday, {day_fewer} = Monday, a = 26, b = 14, using **set 1**.

> The graph shows the number of visitors at a museum on two days. How many more visitors were there on Thursday than on Monday?

Checks: both values are even, on the axis and not multiples of 10. d = 12, which is at least 8 and divisible by 4. a ≠ 2b (28). a + b = 40, which is within 50.

| Option | Rule | Value |
|---|---|---|
| Right answer | 26 − 14 | **12** |
| H | 12 ÷ 2 | 6 |
| S | 26 + 14 | 40 |
| T | a | 26 |

In order: 6, **12**, 26, 40. The right answer is second smallest.

The same values also qualify for **set 2**, since b = 14 is greater than d = 12. Replacing H with F = 14 gives **12**, 14, 26, 40, and the right answer is now the smallest.
