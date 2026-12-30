---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Write three multiple-choice items for a test.

  - Content: line graphs
  - Level: conclude: say what follows from the graph, and nothing more
  - Who takes it: students in grades 9 to 11
  - What the items are about: a line graph of the passengers of two buses in months 1 to 6. Bus 1: 10, 14, 22, 24, 36, 40. Bus 2: 20, 24, 26, 32, 34, 36. The vertical axis runs from 0 to 50 with a number every 10 and a light line every 2

  For each item give me:

  1. the stem, a complete question;
  2. four options, A to D, one of them right;
  3. the letter of the right option, and how one gets to it from the material;
  4. for each wrong option, the mistake that leads a person to it. Use mistakes that people really make. If you know of no such mistake, say so, and give me three options instead of four.

  The options should be of similar length and form. No option should be "all of the above" or "none of the above".
files: none
---

All three items use the same graph.

## Item 1

**Which statement about the two buses follows from the graph?**

- A. Bus 2 gained more passengers than Bus 1 did from month 1 to month 6.
- B. Bus 1 carried more passengers than Bus 2 did over the six months in total.
- C. Bus 1 gained more passengers than Bus 2 did from month 1 to month 6.
- D. Bus 1 gained more passengers than Bus 2 did in every month-to-month step.

**Right answer: C.** Bus 1 rose from 10 to 40, a gain of 30. Bus 2 rose from 20 to 36, a gain of 16.

**Wrong options**

- **A:** Confusing height with steepness. Bus 2's line is higher for most of the graph, so the student says it grew more.
- **B:** Judging the total from where the lines end. Bus 1 finishes higher, but its total is 146 and Bus 2's is 172.
- **D:** Stretching an overall result to every step. From month 3 to month 4, Bus 1 gained 2 and Bus 2 gained 6.

## Item 2

**What does the graph show about the change from month 4 to month 5?**

- A. Bus 1 had fewer passengers than Bus 2 in month 4 and more in month 5.
- B. Some riders left Bus 2 after month 4 and were riding Bus 1 in month 5.
- C. Bus 1 and Bus 2 had equal numbers at one time between months 4 and 5.
- D. Bus 2 had more passengers in month 4 than it went on to have in month 5.

**Right answer: A.** In month 4, Bus 1 had 24 and Bus 2 had 32. In month 5, Bus 1 had 36 and Bus 2 had 34.

**Wrong options**

- **B:** Reading a story about people into two counts. The graph does not show who rode either bus.
- **C:** Treating the point where the lines cross as data. The numbers are monthly, and the line segments only join them.
- **D:** Confusing "fell behind" with "went down". Bus 2 was overtaken, but it rose from 32 to 34.

## Item 3

**Which statement about both buses can be concluded from the graph?**

- A. Both buses will have more passengers in month 7 than they had in month 6.
- B. Both buses gained passengers because more people came to need a bus.
- C. Both buses gained the same number of passengers from each month to the next.
- D. Both buses had more passengers in each of months 2 to 6 than the month before.

**Right answer: D.** Bus 1 goes 10, 14, 22, 24, 36, 40 and Bus 2 goes 20, 24, 26, 32, 34, 36. Every number is larger than the one before it.

**Wrong options**

- **A:** Extending the trend past the data. The graph stops at month 6.
- **B:** Adding a cause. The graph shows that the numbers rose, not why.
- **C:** Taking a steady direction for a steady rate. Both lines always rise, but by different amounts (Bus 1: 4, 8, 2, 12, 4; Bus 2: 4, 2, 6, 2, 2).

## Before you use them

- **How sure I am of the mistakes:** confusing height with steepness (1A) is well documented in research on graph reading. The others are plausible errors of familiar kinds, but I have no data on how often students in grades 9 to 11 make them on items like these. A trial run would show which options nobody picks.
- **Item 2, option C:** this is the hardest one. It is wrong because each number belongs to a whole month, so the crossing does not mark a time when the buses were equal. If your classes have been taught to read between plotted points on graphs like this, replace it.
