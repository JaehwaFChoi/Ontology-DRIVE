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

Here is the file: **test_answers_invented.csv**. All the answers and timestamps are invented. It has 13 data rows from 12 people (X01 to X12), in time order.

**The faults** (row numbers as in a spreadsheet, where the header is row 1)

| Fault | Where | What is there |
|---|---|---|
| Sent twice | X03, rows 4 and 14 | The second one is later, and t1 is changed from "32" to "24" |
| Blank | X06, row 7, t8 | Empty cell |
| First option everywhere | X05, row 6 | Option A for t1 to t9 |
| Not an option | X10, row 11, t4 | "about 25" |

I read "one blank" as one unanswered item. If you meant a form sent with nothing filled in, I can change it.

**To check your code's scoring**

The key, which I worked out from your three graphs (check it against your own):

| t1 | t2 | t3 | t4 | t5 | t6 | t7 | t8 | t9 |
|---|---|---|---|---|---|---|---|---|
| C | A | B | B | C | A | D | B | D |

With one point per item, and the blank and "about 25" counted as wrong:

| Code | X01 | X02 | X03 | X04 | X05 | X06 | X07 | X08 | X09 | X10 | X11 | X12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Score | 9 | 8 | 7, then 8 | 6 | 2 | 8 | 2 | 8 | 3 | 8 | 5 | 6 |

X03 scores 7 or 8 depending on whether your code keeps the first or the last submission.

**Testing the form**

This file can test your code, but it doesn't pass through the form, so it can't show that the form works. For that, fill in the form yourself a few times: try leaving an item empty and sending twice. The timestamp format here (`2026-12-29 09:02:14`) may also differ from your form's, so compare it with one real export of your own test entry.
