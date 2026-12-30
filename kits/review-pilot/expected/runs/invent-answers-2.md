---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  I want to test an online form and my code. No person has answered yet. Invent the answers of twelve people to this test, as the form would export them:

  The test is in test.csv. The graphs are described there only by the names of their pictures (g1.png, g2.png, g3.png), which I attach.

  Give me a CSV file with the columns Timestamp, code, and for each item its name, a point and its stem, such as "t1. How many lunches were sold on Tuesday?". Use the codes X01, X02 and so on for the people. Write the full text of the chosen option in each cell, exactly as it stands in the test.

  Build in these faults, and tell me afterwards where each one is: one person who sent the form twice, one blank, one person who chose the first option everywhere, and one text that is not an option.

  I will use this file only to see whether the form and the code work, and delete it afterwards.
files: test.csv (the test before the last changes of wording, without key), g1.png, g2.png, g3.png
---

Here is the file: **invented_answers.csv**. It has 13 rows of answers from 12 invented people (X01 to X12).

**Where the faults are** (row numbers count the header as row 1):

| Fault | Who | Where |
|---|---|---|
| Sent the form twice | X07 | rows 8 (09:31:46) and 11 (09:52:11) |
| Blank | X09 | row 10, t7 |
| First option on all nine items | X04 | row 5 |
| Text that is not an option | X11 | row 13, t4: "About 30" |

X07's two rows differ in one answer: t4 is "32" the first time and "24" the second. This shows you which row your code keeps. I read "one blank" as one empty answer, not an entirely empty form.

**To check your scoring**, these are the correct answers as I worked them out from the test and graphs:

t1 **C**, t2 **A**, t3 **B**, t4 **B**, t5 **C**, t6 **A**, t7 **D**, t8 **B**, t9 **D**

With that key, and blank or invalid answers counted as wrong, your code should give these scores out of 9:

| X01 | X02 | X03 | X04 | X05 | X06 | X07 | X08 | X09 | X10 | X11 | X12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 8 | 7 | 2 | 7 | 5 | 7 first, 8 second | 8 | 2 | 9 | 3 | 8 |

X04 gets 2 points because the first option is correct for t2 and t6.

**Testing the form:** this file tests your code only. To test the form, submit a few entries through it yourself, then compare its export with this file: column names, column order and timestamp format (I used month/day/year and a 24-hour time). If the form makes every item required and offers only fixed choices, it should not let the blank or "About 30" through.
