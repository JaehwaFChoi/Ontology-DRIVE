---
name: item-analysis
description: Analyzes a multiple-choice test item by item - difficulty, discrimination between high and low scorers, rest correlation, how often each option was chosen, coefficient alpha and the standard error of measurement. Use when many people have answered the same test and the chosen options are stored. Do not use for questionnaires without right answers, or to grade one person.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Which items of my test work, and which don't?
  tools: Python, R, Google Sheets, prompts
  units: ANG-015
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How hard was each item, did it separate stronger from weaker students, who chose which option, and how consistent are the scores?

## When to use, when not

Use it when a group of people answered the same multiple-choice test and you have **the option each of them chose**, not only right or wrong.

Do not use it when

- the items have no right answer, as in a questionnaire: use `kits/questionnaire`;
- fewer than about 30 people answered. The code runs from 10 on, but the numbers of a small group change a great deal from one group to the next. Read the answers and talk with the people instead;
- one file holds several tests of the same people: choose one test at a time;
- you want to compare people who took different tests: the difficulty here is the difficulty *for this group*;
- the answers were invented by an AI. They can show whether the form and this code work, and nothing about the items.

## Data needed

Two CSV files with a header line:

- **the answers:** one row for each person and one column for each item, holding the option chosen (`A`, `B`, …). An empty cell is a blank; it counts as wrong. If there is a column `id`, the code stops when an id appears twice. If one column names the test (as `time` does in the example), the settings choose the rows;
- **the key:** a column `item` with the names of the item columns, and a column with the right option of each.

## How to run

1. Put both files beside the script `item_analysis.py` or `item_analysis.R`.
2. Change only the lines under `# 1 Settings`: the answer file, the column and its value that choose the rows (`column` empty = all rows), the key file and its column, and the letters of the options.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

`item_analysis_sheet.csv` holds the same analysis as formulas for a spreadsheet. The answer file starts in A1 of a tab Answers, the key file in A1 of a tab Items, and the formulas go into a tab Scored. The rows and columns fit the example (posttest, rows 242 to 465; 20 items in D to W).

## Output

| Label | Meaning |
|---|---|
| `students`, `items`, `answers left blank` | what was read |
| `mean score`, `sd of scores` | mean and standard deviation of the number right |
| `alpha` | coefficient alpha: how consistently the items order the students |
| `standard error of measurement` | how far a score typically lies from the score the student would get on average over many such tests |
| `high group`, `low group` | students in the two groups: 27% at each end, with everyone who has the same score as the last one |
| `difficulty 1` … | share of students who had item 1 right. **High means easy** |
| `discrimination 1` … | difficulty in the high group minus difficulty in the low group |
| `rest correlation 1` … | correlation of the item with the score on all *other* items |
| `alpha without 1` … | alpha of the test if the item were left out |
| last three lines | where to look first |

The items are numbered in the order of the key file. The code also writes `item_table.csv` (these numbers) and `option_table.csv` (for each option: how many chose it, and the share among all, the high and the low group).

## Checks

- `students` is the number of people you know took the test.
- Score two students by hand.
- An item with a **negative** rest correlation: look at its key before anything else.
- `none` means that the number does not exist: everyone, or no one, had the item right.
- Programs and AIs differ here. Some correlate an item with the total *including* the item, which makes every item look better. Some cut the two groups at exactly 27% and leave it to the order of the rows who of several students with the same score is in. Some drop blanks instead of counting them as wrong.

## Expected answer

`expected/answers.csv` holds the answers for the posttest of the graph-reading study, `answers-wrong-key.csv` the same with one wrong key. `expected/tests.md` lists the difficult files the code was tried on. `expected/prompts.md` says how the requests did in five runs each, and `expected/runs/` keeps every run.

## Reporting

Say how many people took the test, how many items it has, how blanks were scored, the range of difficulty and of the rest correlations, alpha, and which items were changed or dropped **and why**. The numbers never give the reason; reading the item does.

> The test has … items. Difficulty ran from … to … and the rest correlations from … to …. Coefficient alpha was … (*n* = …). Item … was [corrected, dropped, kept], because ….

If you drop or repair items, report alpha before and after, and say that the second value was computed on the same people who showed you which items to drop.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, the version of the test, the key you used and every correction to it, what you decided for each item and why.

## Connections

- Instead: `questionnaire`, when the items have no right answer
- Next: `two-means`
- Example: `examples/item-analysis/graph-reading/`
