---
name: make-fake-data
description: Gets help with private data without giving the data away. One script counts how many people stand alone with their combination of values, the other makes a file with the same columns and invented rows. Use before giving an AI any file about people, when the file may not leave your computer, or to try out an analysis before the data arrive. Do not use the invented rows to answer a research question.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I get help without giving my data away?
  tools: Python, R, Google Sheets, prompts
  units: ANG-004 ANG-007
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Could somebody in my file be recognized from a combination of columns? And how can an AI help me when I may not show it the file?

## When to use, when not

Use it when

- a file about people may not go into an AI, or you are not sure that it may;
- you want to know how many people are alone with their combination of values;
- the data have not arrived and you want to try your plan and your code on a file of the same form.

Do not use it

- to answer a question. The rows are invented column by column. No column is related to another, and no number computed from them means anything;
- as a permission. A file in which nobody is alone can still be a file you promised not to share.

## Data needed

For `count_alone`: your data file, on your own computer, and the names of the columns that somebody who knows the people could know too.

For `make_fake_data`: **not** your data, but a list of your columns, `columns.csv`, with this first line and one row for each column:

```
column,kind,values,empty
```

| Kind | Values | Example |
|---|---|---|
| `id` | the letters before the number | `F` |
| `group` | the names, separated by semicolons | `usual;practice;feedback` |
| `whole` | the lowest and the highest possible value | `0;20` |
| `decimal` | the lowest and the highest possible value | `1;5` |

`empty` is the share of empty cells, from 0 to 1. Write the lowest and the highest value that are *possible*, not the ones in your file: the oldest person in a file is a real person. `code/make-fake-data/assets/columns.csv` is the list for the example study.

## How to run

1. Run `count_alone` on your own computer, on your own file. Change only `file` and `columns` (names separated by semicolons).
2. Write `columns.csv`.
3. Run `make_fake_data`. Change only `file`, `rows`, `start` (another whole number gives other rows) and `save_as`.
4. Read the invented rows once. No value may be copied from a real person.
5. Give the AI the invented rows with `prompts/make-fake-data/help-without-data.md`. Run the code it helps you with on the real file yourself.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Never ask the user to paste or upload the real file. Tell them how to look something up instead.
- Draw no conclusion from the invented rows.
- If the code stops, give the reader its message. Do not work around it.

`count_alone_sheet.csv` holds the count as formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study. Change the ranges to your columns and rows. Remember that an online spreadsheet is also a place to which data are sent.

## Output

`count_alone`:

| Label | Meaning |
|---|---|
| `columns` | the columns taken together |
| `people` | rows in the file |
| `combinations` | different combinations that occur |
| `smallest group` | the fewest people who share a combination |
| `people alone`, `percent alone` | people whose combination nobody else has |
| `people in groups under 5` | people who share theirs with three others at most |

An empty cell counts as a value of its own.

`make_fake_data`: the file it saved, the number of rows, columns and empty cells, and the rows themselves, to copy.

## Checks

- `people` is the number of rows in your file.
- Add the columns one at a time. `people alone` can only stay the same or grow.
- The first line of the invented file has the same column names, in the same order, as the real one.
- Python and R make the same invented file from the same list and the same `start`.
- Columns that depend on each other in real life do not in the invented file: somebody with a posttest of 3 can be marked as passed.

## Expected answer

`code/make-fake-data/tests/answers.csv` belongs to `make_fake_data` with `code/make-fake-data/assets/columns.csv`, `examples/make-fake-data/graph-reading/answers.csv` to `count_alone` with the example study. `code/make-fake-data/tests/tests.md` lists all files the scripts were tried on, `prompts/make-fake-data/tests.md` the runs of the prompt.

## Reporting

Nothing from the invented rows goes into a report. If an AI helped you this way, say so: "The AI was given the column names and invented rows; it did not see the data."

## Record

Keep: which columns you counted together and the result, your list of columns, the entry and its version, your requests, the date, and the decision you made about the data and why.
