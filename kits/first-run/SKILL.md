---
name: first-run
description: Finds the mean of one column of a data file and counts the empty cells, the shortest script of the code bank. Use when someone runs code for the first time, when a new computer or program has to be tried out, or when a script stops with an error and the cause has to be found. For comparing groups use another entry.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Can I run code I did not write, and read what it prints?
  tools: Python, R, Google Sheets, prompts
  units: ANG-005
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

What is the mean of one column, and from how many values?

## When to use, when not

Use it when

- you have never run a script and want to see one work;
- you want to know whether a program can read your file;
- a longer script stops, and you want to know whether the file or a column name is the reason.

It describes one column. For any comparison or relationship choose the entry that answers your question.

## Data needed

A CSV file with a header line, one row for each person, and at least one column of numbers. An empty cell is a missing value.

## How to run

1. Put the data file beside the script `first_run.py` or `first_run.R`. In an online notebook, upload the file first and paste the script into a cell.
2. Change only the two lines under `# 1 Settings`: the name of the file and the name of the column, exactly as they are written in the file.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

`first_run_sheet.csv` holds the same results as formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, and the column is E. Change the letter and the last row to yours.

## Output

| Label | Meaning |
|---|---|
| `column` | the column that was read |
| `rows` | rows in the file, without the header |
| `missing` | empty cells in the column |
| `n` | numbers in the column |
| `smallest`, `largest` | lowest and highest number |
| `mean` | the sum of the numbers divided by `n` |

## Checks

- `rows` is the number of people you expect.
- `n` plus `missing` is `rows`.
- `smallest` and `largest` are possible values, and the mean lies between them.
- The three programs give the same mean.
- Words for "no answer" are treated differently. Python takes `None`, `NA` and `N/A` for empty cells; R does so only with `NA` and stops at the others; a spreadsheet passes over every word. If `missing` differs, look at the words in the column.

## Expected answer

`expected/answers.csv` holds the answers for the column `pretest` of `study.csv`. `expected/tests.md` lists the other files it was tried on, `expected/prompts.md` the runs of the prompts.

## Reporting

A mean is reported with the number of values it comes from and, in a report, with the standard deviation.

## Record

Keep: the file and the column, the entry and its version, the program and its version, the date, and everything the code printed.

## Connections

- Next: `choose-analysis`
- Example: `examples/first-run/graph-reading/`
