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

Here are the invented answers: 13 submissions from 12 people, because one of them sent the form twice. The file is `invented_answers.csv`, and its contents are:

```csv
Timestamp,code,t1. How many lunches were sold on Tuesday?,t2. How many more lunches were sold on Friday than on Tuesday?,t3. What does the graph show?,t4. How many passengers did Bus 1 have in month 4?,t5. When did Bus 1 have more passengers than Bus 2?,t6. What does the graph show about the two buses?,t7. Half of the people in the North office travel at most how many minutes?,t8. In which office do the travel times of the middle half of the people differ more?,t9. What does the graph show about the two offices?
12/29/2026 9:02:14,X01,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:03:41,X02,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.",People in the South travel longer because they live in the country.
12/29/2026 9:05:08,X03,24,44,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:06:55,X04,24,20,Friday was the day with the most lunches.,32,In months 5 and 6,People like Bus 1 because it is cheaper.,20,"South, because its median is higher.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:08:20,X05,20,20,The kitchen will sell the most on Friday next week.,32,In months 1 to 4,Bus 1 gained more passengers than Bus 2.,30,"South, because its median is higher.",Everyone in the South office travels longer than people in the North.
12/29/2026 9:09:47,X06,24,20,Friday was the day with the most lunches.,24,In month 6 only,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","More people work in the North office, because its box is longer."
12/29/2026 9:11:03,X07,24,20,The kitchen will sell the most on Friday next week.,24,,Bus 2 lost passengers.,44,"North, because its box is longer.",Everyone in the South office travels longer than people in the North.
12/29/2026 9:12:36,X08,32,20,Friday was the day with the most lunches.,22,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,30,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:14:02,X09,24,68,Sales rose every day.,24,In all six months,Bus 1 gained more passengers than Bus 2.,44,"Neither, because both drawings have five marks.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:15:29,X04,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,People like Bus 1 because it is cheaper.,20,"South, because its median is higher.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:17:11,X10,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,about 25,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:18:44,X11,22,10,People like the food on Friday best.,4,In months 1 to 4,Bus 1 gained more passengers than Bus 2.,14,"South, because its lower whisker is longer.",People in the South travel longer because they live in the country.
12/29/2026 9:20:05,X12,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"South, because its lower whisker is longer.","People in the South office typically travel longer, but many times overlap."
```

**Where the faults are** (row numbers as in a spreadsheet, with the header as row 1):

| Fault | Where | What is there |
|---|---|---|
| Sent twice | X04, rows 5 and 11 | The second was sent about 9 minutes later, with t4 changed from 32 to 24 |
| Blank | X07, row 8, t5 | Empty cell |
| First option everywhere | X05, row 6 | Option A for t1 to t9 |
| Text that is not an option | X10, row 12, t7 | "about 25" |

I read "one blank" as one unanswered item. If you meant a whole empty submission, I can change it.

**To check your code's scoring**, these are the points out of 9 by my own key, which I worked out from the graphs and the test (t1 to t9: C, A, B, B, C, A, D, B, D). Check it against yours. A blank or a non-option counts as 0.

| Code | X01 | X02 | X03 | X04 first / second | X05 | X06 | X07 | X08 | X09 | X10 | X11 | X12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Points | 9 | 8 | 8 | 6 / 7 | 2 | 7 | 4 | 6 | 4 | 8 | 1 | 8 |

The column headers and option texts are copied from `test.csv`. The timestamp format (month/day/year) is my assumption, so if your form tool writes dates differently, compare that with a real export. An invented file also can't show whether the form itself records and exports correctly. For that, submit it once or twice yourself and run your code on that export.
