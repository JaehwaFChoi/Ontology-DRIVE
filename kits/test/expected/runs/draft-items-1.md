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

All three items use the same line graph, with the two lines labelled Bus 1 and Bus 2.

## Item 1

**Which statement about the two buses follows from the graph?**

- A. Bus 1 had more passengers than Bus 2 in each of the six months.
- B. Bus 1 had more passengers than Bus 2 over the six months in total.
- C. Bus 1 gained more passengers than Bus 2 from month 1 to month 6.
- D. Bus 1 gained more passengers than Bus 2 from each month to the next.

**Right answer: C.** Bus 1 went from 10 to 40, a gain of 30. Bus 2 went from 20 to 36, a gain of 16.

**Wrong options**

- **A:** The student looks at the end of the graph, where Bus 1 is higher, and applies that to all six months. In months 1 to 4, Bus 2 was higher.
- **B:** The student takes the line that ends highest to be the one with the largest total. The totals are 146 for Bus 1 and 172 for Bus 2.
- **D:** The student turns an overall comparison into a claim about every step. From month 3 to month 4, Bus 1 gained 2 and Bus 2 gained 6.

## Item 2

**Which conclusion about months 1 to 6 can be drawn from the graph?**

- A. Each bus had more passengers every month than in the month before.
- B. Each bus will have more passengers in month 7 than it had in month 6.
- C. Each bus gained the same number of passengers from month to month.
- D. Bus 2 grew more slowly because some of its riders switched to Bus 1.

**Right answer: A.** Both lines go up in every step from month 1 to month 6.

**Wrong options**

- **B:** The student extends the trend past the data. The graph stops at month 6.
- **C:** The student sees a steady upward direction and takes it to mean equal steps. The gains are 4, 8, 2, 12, 4 for Bus 1 and 4, 2, 6, 2, 2 for Bus 2.
- **D:** The student reads a cause into two lines shown together. The graph gives numbers of passengers, not who they were or why the numbers changed.

## Item 3

**The two lines cross between month 4 and month 5. What can be concluded from this?**

- A. Bus 2 had fewer passengers in month 5 than it had in month 4.
- B. Bus 1 had fewer passengers than Bus 2 in month 4 and more in month 5.
- C. Bus 1 began to gain passengers faster than Bus 2 only after month 4.
- D. Both buses had equal numbers of passengers on a day between months 4 and 5.

**Right answer: B.** In month 4, Bus 1 had 24 and Bus 2 had 32. In month 5, Bus 1 had 36 and Bus 2 had 34.

**Wrong options**

- **A:** The student reads "was overtaken" as "went down". Bus 2 rose from 32 to 34.
- **C:** The student confuses which line is higher with which is rising faster, and so thinks faster growth starts where Bus 1 gets ahead. Bus 1 had already gained more from month 2 to month 3 (8 against 2).
- **D:** The student reads the line segments between the points as measured data. The graph gives one number for each month and shows nothing about particular days.

The mistakes listed are my judgement of how students commonly misread graphs; I have not tested these items on students. If you try them out and hardly anyone picks a particular wrong option, that is the one to replace.
