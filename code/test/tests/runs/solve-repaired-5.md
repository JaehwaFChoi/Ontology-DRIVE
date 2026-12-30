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

## Graph 1: lunches sold
Values read from the bars: Mon 32, Tue 24, Wed 38, Thu 26, Fri 44.

**t1. Lunches sold on Tuesday: C**
The Tuesday bar is at 24. A (20) and D (22) don't match the bar, and B (32) is Monday.

**t2. How many more on Friday than on Tuesday: A**
44 − 24 = 20. B (10) is not the difference, C (68) is the sum, and D (44) is Friday's total.

**t3. What the graph shows: B**
Friday has the tallest bar (44). A predicts next week, which the graph does not cover. C is about what people like, but the graph only counts sales. D is false because sales fell from Monday to Tuesday and from Wednesday to Thursday.

## Graph 2: bus passengers

| Month | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Bus 1 (solid) | 10 | 14 | 22 | 24 | 36 | 40 |
| Bus 2 (dashed) | 20 | 24 | 26 | 32 | 34 | 36 |

**t4. Bus 1 in month 4: B**
The solid line is at 24. A (32) is Bus 2, C (4) is the month number, and D (22) is month 3.

**t5. When Bus 1 had more passengers than Bus 2: C**
Only in months 5 (36 vs 34) and 6 (40 vs 36). A is when Bus 2 had more, B leaves out month 5, and D is false.

**t6. What the graph shows about the buses: A**
Bus 1 gained 40 − 10 = 30 and Bus 2 gained 36 − 20 = 16. B is a prediction beyond month 6. C gives a reason involving price, which the graph says nothing about. D is false because Bus 2 rose every month.

## Graph 3: travel times

| Office | Minimum | Lower quartile | Median | Upper quartile | Maximum |
|---|---|---|---|---|---|
| North | 6 | 14 | 20 | 30 | 44 |
| South | 10 | 22 | 28 | 34 | 40 |

**t7. North: half travel this long or less: D**
This is the median, 20. A (30) is the upper quartile, B (44) is the maximum, and C (14) is the lower quartile.

**t8. Where the middle half differs more: B**
The middle half is the box. North spans 30 − 14 = 16 minutes and South 34 − 22 = 12. A uses the median, which measures the center, not the spread. C is wrong because having five marks each says nothing about how far apart they are. D uses the whisker, which lies outside the middle half.

**t9. What the graph shows about the offices: D**
South's median is higher (28 vs 20), and the two ranges overlap widely. A is false: North's longest time (44) exceeds South's longest (40). B gives a cause the graph does not show. C is wrong because box length shows spread, not the number of people.

## Answers

| Item | Right letter(s) |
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
