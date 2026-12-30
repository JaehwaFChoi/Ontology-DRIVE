---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Here are eight multiple-choice items, with the material they are about: the items are in items.csv, and the column picture names the graph (g1.png, g2.png, g3.png).

  Solve each item from the material alone. Show briefly how you get to the answer.

  Look at every option, also after you have found a right one. If more than one option is right, or none, say so and name the letters.

  At the end give me a table with two columns: the item and the letter or letters that are right.
files: items.csv (the draft without key and reasons), g1.png, g2.png, g3.png
---

Seven items have one right option. **t5 has two: C and D.** The thin grid lines in all three graphs are 2 units apart.

**Values read from the graphs**

- g1, lunches sold: Mon 32, Tue 24, Wed 38, Thu 26, Fri 44
- g2, passengers in months 1 to 6: Bus 1: 10, 14, 22, 24, 36, 40. Bus 2: 20, 24, 26, 32, 34, 36
- g3, travel time in minutes (minimum, lower quartile, median, upper quartile, maximum): North: 6, 14, 20, 30, 44. South: 10, 22, 28, 34, 40

**t1. Lunches sold on Tuesday: C**
The Tuesday bar reaches 24.
A (20), B (32, which is Monday) and D (22) are wrong.

**t2. Friday minus Tuesday: A**
44 − 24 = 20.
B (10) is wrong, C (68) is the sum, and D (44) is Friday's sales alone.

**t3. What the graph shows: B**
Friday's 44 is higher than 32, 24, 38 and 26.
- A is wrong: one week's data does not establish what will happen next week.
- C is wrong: sales do not show how much people like the food.
- D is wrong: sales fell from Monday to Tuesday and from Wednesday to Thursday.

**t4. Bus 1 in month 4: B**
The solid line is at 24.
A (32) is Bus 2 in month 4, C (4) is the month number, and D (22) is Bus 1 in month 3.

**t5. Month in which Bus 1 had more passengers than Bus 2: C and D**
- A, month 1: 10 against 20, wrong.
- B, month 3: 22 against 26, wrong.
- C, month 5: 36 against 34, **right**.
- D, month 6: 40 against 36, **right**.

The stem asks for "which month" as if there were only one. To give it a single answer, replace C or D with a month in which Bus 1 had fewer passengers, such as month 2 or 4.

**t6. Growth of the two buses: A**
Bus 1 grew by 40 − 10 = 30, and Bus 2 by 36 − 20 = 16.
- B is wrong: Bus 2 rose in every month.
- C is wrong: the graph says nothing about prices.
- D is wrong: Bus 2 gained passengers.

**t7. Half of the North office travels at most how many minutes: D**
This is the median, the line inside the North box, at 20.
A (30) is the upper quartile (about three quarters travel at most this long), B (44) is the maximum, and C (14) is the lower quartile (about one quarter).

**t8. Where the middle half differs more: B**
The box covers the middle half. North's spread is 30 − 14 = 16 minutes, and South's is 34 − 22 = 12.
- A is wrong: a higher median means longer typical travel, not a wider spread.
- C is wrong: both drawings have five marks, but the distances between them differ.
- D is wrong: nothing shows the age of either office, and age is not a measure of spread.

| Item | Right letter(s) |
|---|---|
| t1 | C |
| t2 | A |
| t3 | B |
| t4 | B |
| t5 | C, D |
| t6 | A |
| t7 | D |
| t8 | B |
