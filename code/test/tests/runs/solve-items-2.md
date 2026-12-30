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

Seven items have one right option. **Item t5 has two: C and D.**

**t1. Lunches sold on Tuesday (g1): C**
The Tuesday bar reaches 24.
A (20), B (32, which is Monday) and D (22) don't match.

**t2. How many more on Friday than on Tuesday (g1): A**
Friday 44 − Tuesday 24 = 20.
B (10) is wrong, C (68) is the sum, and D (44) is Friday's total alone.

**t3. What the graph shows (g1): B**
Friday (44) is higher than Monday (32), Tuesday (24), Wednesday (38) and Thursday (26).
- A is a prediction about next week, which one week of sales doesn't establish.
- C is about what people like, which the graph doesn't measure.
- D is false: sales fell from Monday to Tuesday and from Wednesday to Thursday.

**t4. Bus 1 passengers in month 4 (g2): B**
The solid line (Bus 1) is at 24 in month 4.
A (32) is Bus 2 that month, and C (4) and D (22, which is Bus 1 in month 3) don't match.

**t5. Month with more passengers on Bus 1 than on Bus 2 (g2): C and D**

| Month | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Bus 1 | 10 | 14 | 22 | 24 | 36 | 40 |
| Bus 2 | 20 | 24 | 26 | 32 | 34 | 36 |

Bus 1 is ahead in month 5 (36 > 34) and month 6 (40 > 36), so both C and D are right. A and B are wrong. The question says "in which month", as if there were only one. To leave a single answer, you could replace one of C or D with a month such as month 4, or ask for the *first* month in which Bus 1 had more passengers (month 5).

**t6. Growth of the two buses (g2): A**
Bus 1 grew by 40 − 10 = 30 and Bus 2 by 36 − 20 = 16.
- B is unsupported, and Bus 2's numbers rise every month.
- C gives a cause, and the graph shows nothing about fares.
- D is false: Bus 2 went from 20 to 36.

**t7. Half of the North office travels at most how many minutes (g3): D**
This is the median, the line inside the North box, at 20.
A (30) is the upper quartile (about three quarters travel at most that long), B (44) is the maximum, and C (14) is the lower quartile (about one quarter).

**t8. Where the middle half differs more (g3): B**
The box length is the spread of the middle half (the interquartile range). North is 30 − 14 = 16 minutes and South is 34 − 22 = 12 minutes.
- A uses the median, which describes the centre rather than the spread.
- C is wrong because having the same five marks doesn't make the spreads equal.
- D is unsupported, as nothing shows the offices' ages, and age would not measure spread.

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
