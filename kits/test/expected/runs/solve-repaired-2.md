---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Here are nine multiple-choice items, with the material they are about: the items are in items.csv, and the column picture names the graph (g1.png, g2.png, g3.png).

  Solve each item from the material alone. Show briefly how you get to the answer.

  Look at every option, also after you have found a right one. If more than one option is right, or none, say so and name the letters.

  At the end give me a table with two columns: the item and the letter or letters that are right.
files: items.csv (the nine repaired items without key and reasons), g1.png, g2.png, g3.png
---

Each of the nine items has exactly one right option.

## Graph 1: lunches sold (bar chart)

Readings (each thin gridline is 2): Mon 32, Tue 24, Wed 38, Thu 26, Fri 44.

**t1. Lunches sold on Tuesday: C (24)**
The Tuesday bar ends at 24. A (20) and D (22) are below the top of the bar, and B (32) is Monday.

**t2. How many more on Friday than on Tuesday: A (20)**
44 − 24 = 20. B (10) is not the difference, C (68) is the sum, and D (44) is Friday's total.

**t3. What the graph shows: B**
Friday's bar (44) is the tallest of the five days. A predicts next week, C claims something about liking the food, which sales don't measure, and D is false because sales fell from Monday to Tuesday and from Wednesday to Thursday.

## Graph 2: bus passengers (line graph)

| Month | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Bus 1 (solid) | 10 | 14 | 22 | 24 | 36 | 40 |
| Bus 2 (dashed) | 20 | 24 | 26 | 32 | 34 | 36 |

**t4. Bus 1 in month 4: B (24)**
A (32) is Bus 2 in month 4, C (4) is the month number, and D (22) is Bus 1 in month 3.

**t5. When Bus 1 had more than Bus 2: C (months 5 and 6)**
36 > 34 and 40 > 36. In months 1 to 4 Bus 1 had fewer, so A and D are wrong. B leaves out month 5.

**t6. What the graph shows: A**
Bus 1 gained 40 − 10 = 30 and Bus 2 gained 36 − 20 = 16. B predicts the future, C brings in price and preference, which aren't shown, and D is false because Bus 2 rose.

## Graph 3: travel times (box plots)

| Office | Minimum | Lower quartile | Median | Upper quartile | Maximum |
|---|---|---|---|---|---|
| North | 6 | 14 | 20 | 30 | 44 |
| South | 10 | 22 | 28 | 34 | 40 |

**t7. North median: D (20)**
"Half this long or less, half this long or more" is the median. A (30) is the upper quartile, B (44) the maximum, and C (14) the lower quartile.

**t8. Where the middle half differ more: B (North, longer box)**
The box holds the middle half: North spans 30 − 14 = 16 minutes and South 34 − 22 = 12. A uses the median, which measures centre rather than spread. C is wrong because both having five marks says nothing about their spacing. D is wrong because a whisker shows the lowest part of the data, not the middle half (South's lower whisker is indeed longer, 12 against 8).

**t9. Comparing the offices: D**
South's median is higher (28 against 20), and the two ranges overlap widely. A is false: for example, the longest North time (44) exceeds the longest South time (40). B gives a cause the graph doesn't show. C is wrong because box length shows spread, not the number of people.

## Answers

| Item | Right option(s) |
|---|---|
| t1 | C |
| t2 | A |
| t3 | B |
| t4 | B |
| t5 | C |
| t6 | A |
| t7 | D |
| t8 | B |
| t9 | D |
