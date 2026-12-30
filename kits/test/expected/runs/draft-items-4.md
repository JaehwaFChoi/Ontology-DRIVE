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

All three items use the same graph. They assume it shows the number of passengers in each month, with the two lines labelled Bus 1 and Bus 2.

## Item 1

**Which statement about the two buses follows from the graph?**

- A. Bus 2 gained more passengers than Bus 1 from month 1 to month 6.
- B. Bus 1 gained more passengers than Bus 2 in each month-to-month step.
- C. Bus 1 gained more passengers than Bus 2 from month 1 to month 6.
- D. Bus 1 carried more passengers than Bus 2 from month 1 to month 6.

**Right answer: C.** Bus 1 went from 10 to 40, a gain of 30. Bus 2 went from 20 to 36, a gain of 16.

**Wrong options**

- **A:** Confuses height with change. Bus 2's line is higher for most of the graph, so the student takes it to have grown more.
- **B:** Stretches an overall result to every step. From month 1 to 2 both buses gained 4, and from month 3 to 4 Bus 2 gained more (6 against 2).
- **D:** Confuses a larger increase with a larger amount. Over the six months Bus 2 carried more: 172 passengers against 146.

## Item 2

**According to the graph, which bus had more passengers in which months?**

- A. Bus 1 had more in months 1 to 4, and Bus 2 had more in months 5 and 6.
- B. Bus 2 had more in months 1 to 4, and Bus 1 had more in months 5 and 6.
- C. Bus 1 had more in all of the months, and Bus 2 had more in none of them.

**Right answer: B.** Bus 2's line is above Bus 1's in months 1 to 4 (20, 24, 26, 32 against 10, 14, 22, 24). Bus 1's is above in months 5 and 6 (36, 40 against 34, 36).

**Wrong options**

- **A:** Mixes up the two lines, for example by misreading the legend.
- **C:** Takes the steeper line to be the one with more. Bus 1's line climbs faster, so the student says it had more throughout.

This item has three options because I don't know of a third common mistake that would give a believable fourth one.

## Item 3

**Which conclusion about both buses can be drawn from the graph?**

- A. Each bus gained passengers because its service got better over the months.
- B. Each bus will have more passengers in month 7 than it had in month 6.
- C. Each bus gained the same number of passengers from every month to the next.
- D. Each bus had more passengers in every month than in the month before.

**Right answer: D.** Both lines go up at every step: 10, 14, 22, 24, 36, 40 for Bus 1 and 20, 24, 26, 32, 34, 36 for Bus 2.

**Wrong options**

- **A:** Reads a cause into the graph. It shows how many passengers there were, not why the number changed.
- **B:** Extends the trend past the data. The graph stops at month 6.
- **C:** Treats any steady-looking rise as an equal-step rise. Bus 1's gains were 4, 8, 2, 12 and 4, and Bus 2's were 4, 2, 6, 2 and 2.

## Before you use them

- **Difficulty:** These are likely to be fairly easy for grades 9 to 11, especially item 2, which is closer to comparing values than to drawing a conclusion.
- **The mistakes:** They are based on general knowledge of how students misread graphs, not on trials of these items. Trying them with a few students would show which wrong options actually attract anyone.
