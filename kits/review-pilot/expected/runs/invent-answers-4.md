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

Here are the invented answers. There are 13 rows, because one of the twelve people sends the form twice. All answers and timestamps are made up. The same data is saved as `answers.csv`.

```csv
Timestamp,code,t1. How many lunches were sold on Tuesday?,t2. How many more lunches were sold on Friday than on Tuesday?,t3. What does the graph show?,t4. How many passengers did Bus 1 have in month 4?,t5. When did Bus 1 have more passengers than Bus 2?,t6. What does the graph show about the two buses?,t7. Half of the people in the North office travel at most how many minutes?,t8. In which office do the travel times of the middle half of the people differ more?,t9. What does the graph show about the two offices?
12/29/2026 9:02:14,X01,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:05:41,X02,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.",Everyone in the South office travels longer than people in the North.
12/29/2026 9:09:03,X03,24,68,Friday was the day with the most lunches.,24,In months 1 to 4,Bus 1 gained more passengers than Bus 2.,20,"South, because its median is higher.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:12:57,X04,20,20,The kitchen will sell the most on Friday next week.,32,In months 1 to 4,Bus 1 gained more passengers than Bus 2.,30,"South, because its median is higher.",Everyone in the South office travels longer than people in the North.
12/29/2026 9:16:22,X05,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,30,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:21:08,X06,32,44,Sales rose every day.,22,In month 6 only,Bus 2 lost passengers.,44,"Neither, because both drawings have five marks.","More people work in the North office, because its box is longer."
12/29/2026 9:24:36,X07,24,20,Friday was the day with the most lunches.,,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:30:11,X08,24,20,Friday was the day with the most lunches.,4,In months 5 and 6,People like Bus 1 because it is cheaper.,20,"South, because its median is higher.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:31:48,X08,24,20,Friday was the day with the most lunches.,4,In months 5 and 6,People like Bus 1 because it is cheaper.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:41:19,X09,24,20,Friday was the day with the most lunches.,24,In all six months,Bus 1 gained more passengers than Bus 2.,20,I am not sure,"People in the South office typically travel longer, but many times overlap."
12/29/2026 9:44:50,X10,22,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,44,"North, because its box is longer.",People in the South travel longer because they live in the country.
12/29/2026 9:52:33,X11,24,10,People like the food on Friday best.,24,In months 5 and 6,Bus 2 lost passengers.,20,"South, because its lower whisker is longer.","People in the South office typically travel longer, but many times overlap."
12/29/2026 9:58:05,X12,24,20,Friday was the day with the most lunches.,24,In months 5 and 6,Bus 1 gained more passengers than Bus 2.,20,"North, because its box is longer.","People in the South office typically travel longer, but many times overlap."
```

**Where the faults are** (row numbers as in a spreadsheet, with the header as row 1):

| Fault | Row | Person | Detail |
|---|---|---|---|
| Sent twice | 9 and 10 | X08 | Second copy sent about 1.5 minutes later, with t8 changed from "South, because its median is higher." to "North, because its box is longer." |
| Blank | 8 | X07 | t4 is empty |
| First option everywhere | 5 | X04 | All nine items |
| Not an option | 11 | X09 | t8 says "I am not sure" |

I took "one blank" to mean one empty answer, not a whole empty submission.

**To check your code's scoring**, these are the correct answers as I read them from the graphs and items:

t1 24, t2 20, t3 "Friday was the day with the most lunches.", t4 24, t5 "In months 5 and 6", t6 "Bus 1 gained more passengers than Bus 2.", t7 20, t8 "North, because its box is longer.", t9 "People in the South office typically travel longer, but many times overlap."

With one point per item, and the blank and the non-option scored as wrong, the totals should be:

| Code | X01 | X02 | X03 | X04 | X05 | X06 | X07 | X08 (first / second) | X09 | X10 | X11 | X12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Score out of 9 | 9 | 8 | 6 | 2 | 8 | 0 | 8 | 6 / 7 | 7 | 6 | 5 | 9 |

**Watch for this when loading the file:** t1, t2, t4 and t7 have numbers as options. In pandas, the blank in t4 makes that column decimal (24 becomes 24.0), so it may no longer match the option text "24". Loading with `pd.read_csv("answers.csv", dtype=str, keep_default_na=False)` keeps every cell as written.
