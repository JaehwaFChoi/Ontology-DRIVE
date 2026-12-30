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

Here is the file, `invented_answers.csv`. All of the answers are invented: 13 rows for 12 people, because one of them sent the form twice.

```csv
Timestamp,code,t1. How many lunches were sold on Tuesday?,t2. How many more lunches were sold on Friday than on Tuesday?,t3. What does the graph show?,t4. How many passengers did Bus 1 have in month 4?,t5. When did Bus 1 have more passengers than Bus 2?,t6. What does the graph show about the two buses?,t7. Half of the people in the North office travel at most how many minutes?,t8. In which office do the travel times of the middle half of the people differ more?,t9. What does the graph show about the two offices?
12/29/2026 09:02:14,X01,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:03:51,X02,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.",People in the South travel longer because they live in the country.
12/29/2026 09:05:08,X03,24,44,Friday was the day with the most lunches.,24,In month 6 only,Bus 1 gained more passengers than Bus 2.,20,"South, because its median is higher.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:06:40,X04,24,20,Friday was the day with the most lunches.,22,In months 5 and 6,People like Bus 1 because it is cheaper.,44,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:08:27,X05,32,20,Friday was the day with the most lunches.,32,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.",Everyone in the South office travels longer than people in the North.
12/29/2026 09:10:03,X06,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 2 lost passengers.,20,"South, because its lower whisker is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:11:45,X07,20,20,The kitchen will sell the most on Friday next week.,32,In months 1 to 4,Bus 1 gained more passengers than Bus 2.,30,"South, because its median is higher.",Everyone in the South office travels longer than people in the North.
12/29/2026 09:13:19,X08,24,68,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,44,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:15:02,X04,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,People like Bus 1 because it is cheaper.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:16:36,X09,24,20,Friday was the day with the most lunches.,24,In months 1 to 4,,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:18:22,X10,22,20,Friday was the day with the most lunches.,4,In all six months,Bus 2 will have no passengers next month.,30,"South, because its median is higher.","More people work in the North office, because its box is longer."
12/29/2026 09:20:57,X11,24,20,Friday was the day with the most lunches.,24,Months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"Neither, because both drawings have five marks.","People in the South office typically travel longer, but many times overlap."
12/29/2026 09:23:30,X12,24,20,The kitchen will sell the most on Friday next week.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
```

**Where the faults are** (row numbers as in a spreadsheet, with the header as row 1)

| Fault | Where | What is there |
|---|---|---|
| Sent twice | X04, rows 5 and 10 | The second submission changes t4 (22 to 24) and t7 (44 to 20), so you can see which one your code keeps |
| Blank | X09, row 11, t6 | Empty cell |
| First option everywhere | X07, row 8 | Option A on all nine items |
| Not an option | X11, row 13, t5 | "Months 5 and 6"; the real option is "In months 5 and 6" |

I read "one blank" as one unanswered item. If you meant a completely empty submission, that needs a different row.

**To check your scoring**

This is the key I worked out from the graphs and used here. Compare it with yours.

| t1 | t2 | t3 | t4 | t5 | t6 | t7 | t8 | t9 |
|---|---|---|---|---|---|---|---|---|
| C (24) | A (20) | B | B (24) | C | A | D (20) | B | D |

With this key, and the blank and the non-option counted as wrong, the number correct out of 9 should be:

| X01 | X02 | X03 | X04 first / second | X05 | X06 | X07 | X08 | X09 | X10 | X11 | X12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 8 | 6 | 6 / 8 | 6 | 7 | 2 | 7 | 7 | 2 | 7 | 8 |

**About testing the form:** this file can test your code, but it doesn't show that the form works. For that, submit a few entries through the form itself and compare its export with this file, especially the column names and the timestamp format. I assumed month/day/year with a 24-hour time. If your form only allows the listed options and requires every item, it won't let you produce the blank or the non-option.
