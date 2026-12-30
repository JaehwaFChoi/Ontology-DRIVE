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

All three items use your graph of Bus 1 and Bus 2.

## Item 1

**Which statement about months 1 to 6 follows from the graph?**

- A. Bus 1 carried more passengers in all six months combined than Bus 2.
- B. Bus 1 added more passengers from month 1 to month 6 than Bus 2.
- C. Bus 1 had fewer passengers in each of the six months than Bus 2.
- D. Bus 1 added more passengers from each month to the next than Bus 2.

**Right answer: B.** Bus 1 went from 10 to 40, a gain of 30. Bus 2 went from 20 to 36, a gain of 16.

**Wrong options**
- **A:** Judging the total by where the lines end, or by which climbs more steeply. The totals are 146 for Bus 1 and 172 for Bus 2.
- **C:** Reading the first few months and applying that to all six, missing that the lines cross. Bus 1 is higher in months 5 and 6.
- **D:** Turning an overall trend into a rule for every step. From month 3 to month 4, Bus 1 added 2 and Bus 2 added 6.

## Item 2

**Which statement about the change from month 4 to month 5 follows from the graph?**

- A. Bus 2 lost some of its riders to Bus 1.
- B. Bus 2 had fewer riders than it had before.
- C. Bus 1 drew more riders by improving its service.
- D. Bus 1 gained more riders than Bus 2 did.

**Right answer: D.** Bus 1 rose from 24 to 36, a gain of 12. Bus 2 rose from 32 to 34, a gain of 2.

**Wrong options**
- **A:** Assuming that when one line overtakes another, riders have moved across. The graph shows only how many rode each bus, not who they were.
- **B:** Reading "fell behind" as "went down". Bus 2 dropped below Bus 1 but still gained 2.
- **C:** Adding a familiar explanation to a change. The graph gives no reason for the rise.

## Item 3

**What can be concluded from the graph about the passengers in month 7?**

- A. Either bus may have more or fewer than in month 6.
- B. Both buses will have more than they had in month 6.
- C. Bus 1 will still have more than Bus 2, as in month 6.
- D. Bus 1 will have about 46, which is 6 more than in month 6.

**Right answer: A.** The graph stops at month 6. Past rises do not settle what happens next.

**Wrong options**
- **B:** Assuming that a line which has always risen must keep rising.
- **C:** Assuming that the latest order of the two buses will stay. It had already changed once, between months 4 and 5.
- **D:** Extending the average rise as if it were fixed. Bus 1 gained 30 over five steps, or 6 per step, but the single steps ranged from 2 to 12.

## Before you use them

- **Item 3 may be easy to guess.** Its right answer is the only cautious one, so a test-wise student could pick it without reading the graph.
- **The mistakes are not tested on your students.** They come from general knowledge of how people misread graphs. A in item 2 is the one I am least sure is common, so check after a trial run that some students choose it.
- **Wording:** item 2 says "riders" to keep the options short. If your graph and lessons say "passengers", use that word throughout.
