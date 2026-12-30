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

All three items use your graph. They assume its two lines are labelled Bus 1 and Bus 2, and that each point is the number of passengers in that month.

## Item 1

**According to the graph, which statement about months 1 to 6 is true?**

- A. Bus 1 carried more passengers than Bus 2 over the six months combined.
- B. Bus 1's monthly number rose more than Bus 2's from month 1 to month 6.
- C. Bus 2's monthly number rose more than Bus 1's from month 1 to month 6.
- D. Bus 1's monthly number rose more than Bus 2's in every month-to-month step.

**Right answer: B.** Bus 1 goes from 10 to 40, a rise of 30. Bus 2 goes from 20 to 36, a rise of 16.

**Wrong options**
- **A:** Judges the whole period by where the lines end, or by which line climbs more. The totals are 146 for Bus 1 and 172 for Bus 2.
- **C:** Confuses height with change. Bus 2's line is higher for most of the graph, so it is taken to have grown more.
- **D:** Turns an overall trend into a rule for every step. From month 3 to month 4, Bus 1 rose by 2 and Bus 2 by 6.

## Item 2

**The two lines cross between month 4 and month 5. What can you conclude from this?**

- A. The two buses had equal numbers of passengers late in month 4.
- B. The two buses had equal total numbers of passengers by month 5.
- C. Bus 1 had fewer passengers than Bus 2 in month 4 and more in month 5.
- D. Bus 1 gained some passengers in month 5 who had stopped using Bus 2.

**Right answer: C.** In month 4, Bus 1 has 24 and Bus 2 has 32. In month 5, Bus 1 has 36 and Bus 2 has 34.

**Wrong options**
- **A:** Reads the line between two monthly points as measured data, so the crossing is taken as a real moment with equal numbers.
- **B:** Reads monthly numbers as running totals. Through month 5, the totals are 106 for Bus 1 and 136 for Bus 2.
- **D:** Reads crossing lines as one bus taking riders from the other. The graph does not show who the riders are, and Bus 2's number also rose from month 4 to month 5.

## Item 3

**Which statement about Bus 1 can be concluded from the graph alone?**

- A. It had four times as many passengers in month 6 as in month 1.
- B. It will have more than 40 passengers when month 7 comes.
- C. It gained passengers because its service improved over the months.
- D. It gained the same number of passengers from each month to the next.

**Right answer: A.** Bus 1 has 10 passengers in month 1 and 40 in month 6, and 40 is four times 10.

**Wrong options**
- **B:** Extends the trend past the data. The graph stops at month 6.
- **C:** Adds a likely-sounding cause from everyday knowledge. The graph shows how the number changed, not why.
- **D:** Treats a generally rising line as a steady one. The rises are 4, 8, 2, 12 and 4.

## Before you use them

- **Mistakes behind the wrong options:** these are based on known kinds of graph-reading errors and my judgment of how students reason. I have not tested these items with students, so check after the first use which options nobody chose.
- **Difficulty:** for grades 9 to 11, I expect items 1 and 3 to be easy to moderate. Item 2's right answer is the easiest to check directly against the graph.
