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

Seven items have exactly one right option. **t5 has two: C and D.**

**Values read from the graphs**

- g1 (lunches): Mon 32, Tue 24, Wed 38, Thu 26, Fri 44
- g2 (months 1 to 6): Bus 1 = 10, 14, 22, 24, 36, 40; Bus 2 = 20, 24, 26, 32, 34, 36
- g3 (minimum, lower quartile, median, upper quartile, maximum): North 6, 14, 20, 30, 44; South 10, 22, 28, 34, 40

**t1. Lunches sold on Tuesday: C**
The Tuesday bar reaches 24. A (20) and D (22) match no day, and B (32) is Monday.

**t2. How many more on Friday than Tuesday: A**
44 − 24 = 20. B (10) is wrong, C (68) is the sum, and D (44) is Friday's total.

**t3. What the graph shows: B**
Friday's 44 is higher than 32, 24, 38 and 26.
- A is a prediction about next week, which one week of data does not establish.
- C is about what people like, which sales alone do not show.
- D is false: sales fell from Monday to Tuesday and from Wednesday to Thursday.

**t4. Bus 1 passengers in month 4: B**
The solid line is at 24. A (32) is Bus 2 in month 4, C (4) is the month number, and D (22) is Bus 1 in month 3.

**t5. Month when Bus 1 had more passengers than Bus 2: C and D**
- A, month 1: 10 against 20, no.
- B, month 3: 22 against 26, no.
- C, month 5: 36 against 34, **yes**.
- D, month 6: 40 against 36, **yes**.

To leave one right answer, replace C or D with a month in which Bus 1 was behind, such as month 2 or month 4.

**t6. Growth of the two buses: A**
Bus 1 grew by 40 − 10 = 30 and Bus 2 by 36 − 20 = 16.
- B is unsupported: Bus 2's numbers rise every month.
- C gives a cause (price) that is not in the graph.
- D is false: Bus 2 gained 16.

**t7. Half of the North office travels at most how many minutes: D**
This is the median, 20. A (30) is the upper quartile (three quarters travel at most that), B (44) is the maximum (everyone does), and C (14) is the lower quartile (one quarter does).

The wording could be tighter. If "half" is read as "at least half", then 30 and 44 are also true. "What is the median travel time in the North office?" or "What is the smallest time within which at least half travel?" avoids this.

**t8. Where the middle half differs more: B**
The box length is the spread of the middle half: North 30 − 14 = 16 minutes, South 34 − 22 = 12 minutes.
- A uses the median, which shows the centre, not the spread.
- C is wrong because having five marks each says nothing about how far apart they are.
- D uses the office's age, which is not in the material.

| Item | Right letter(s) |
|---|---|
| t1 | C |
| t2 | A |
| t3 | B |
| t4 | B |
| t5 | **C, D** |
| t6 | A |
| t7 | D |
| t8 | B |
