---
name: clean-data
description: Cleans a data table without touching the original. Three scripts - list what breaks the rules (repeated ids, names typed in another way, text in number columns, impossible values), apply a list of changes in which every change has a reason, and compare any two versions of a file to find rows that disappeared and cells that changed. Use before every analysis, and whenever a person, a program or an AI has changed a data file. Do not use to decide what to do about missing values (missing-values) or to remove people because their results look unusual.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: What is wrong in my data file, and what exactly was changed?
  tools: Python, R, Google Sheets, prompts
  units: ANG-012
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

What in this file cannot be right, what was changed because of it, and who or what got lost on the way?

## When to use, when not

Use it for a table with one row for each person (or case) and a column with an id.

- `find_problems` when a file is new. It changes nothing.
- `apply_changes` when you have decided about every problem. It makes the clean file from the original and your list.
- `compare_files` when somebody or something else has changed a file, an AI too. It needs only the two files.

Do not use it

- to fill empty cells or to choose how to treat missing values: that is a decision about the analysis;
- to take out people because their values are unusual but possible;
- for a file in which one person has several rows on purpose (one row for each time). The scripts would report every second row.

## Data needed

A CSV file with a header line, and `rules.csv`, one line for each column of the data:

| Column of `rules.csv` | Content |
|---|---|
| `column` | the name of the column in the data |
| `kind` | `id`, `name` (a few fixed words) or `number` |
| `low`, `high` | the lowest and the highest possible number; empty for no limit |
| `allowed` | for a name: the allowed words, with a bar between them, such as `yes\|no` |

`assets/rules.csv` holds the rules of the example. Take the limits from the codebook, not from the data. Where the codebook has no limit, choose the point above which you would look at the form again (the example uses 300 for minutes).

## How to run

1. Put the data, `rules.csv` and the scripts in one folder.
2. Run `find_problems`. It writes `problems.csv`, with two empty columns at the end: `new` and `reason`.
3. Look at the forms or tests. Fill in both columns for every line. Leave `new` empty to make the cell empty. Write `remove` for a row to be taken out. If the value is right, write it again in `new` and say so in `reason`. If two people share one id, write `id` as the column and a new id in `new`. Add a line for anything else you change. Save the file as `changes.csv`.
4. Run `apply_changes`. It writes the clean file and stops if a line of the list does not fit the original.
5. Run `find_problems` on the clean file. It should find none.
6. Run `compare_files` on the original and the clean file, with `changes.csv` as the log. It should find no difference that is not in the log. To check a file without a log, set `changes_file` to `""`.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Never fill in `new` as if it were decided. Propose a value and a reason, say what the proposal rests on, and let the reader decide. If the file cannot show the right value, say so.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

`clean_data_sheet.csv` holds the counts as formulas for a spreadsheet: the original in a tab named Raw, the clean file without computed columns in a tab named Clean, and an empty tab named Check. The ranges fit the example. In a spreadsheet you make the changes by hand, so the tab Check matters.

## Output

`find_problems`

| Label | Meaning |
|---|---|
| `rows`, `different ids` | lines of data and different people |
| `rows with an id seen before` | how many rows are too many |
| `rows that are full copies` | how many of these repeat an earlier row in every cell |
| `name not in the rules` … `above the highest value` | cells of each kind |
| `empty cells` | cells without a value |
| `lines in the list of problems` | length of `problems.csv`. `line` there is the line in the data file; the header is line 1 |

`apply_changes`

| Label | Meaning |
|---|---|
| `rows before`, `rows removed`, `rows after` | the second and the third add up to the first |
| `people before`, `people after` | different ids |
| `cells changed`, `of these, made empty` | how many values are new, and how many are now missing |
| `values looked at and kept` | lines of the list where the old value was right |
| `groups`, `people in each group` | names after the cleaning, in the same order as the numbers |

`compare_files`

| Label | Meaning |
|---|---|
| `people lost`, `people added`, `ids lost` | who is in only one of the files |
| `columns lost`, `columns added` | columns that are in only one of the files |
| `cells changed` | cells of the same person and column with another value (`5` and `5.0` are the same) |
| `empty cells that were filled` | values that somebody made up or looked up |
| `cells that were made empty` | values that are gone |
| `differences not in the log` | lost people and changed cells that `changes.csv` does not mention |

It also writes `differences.csv`, one line for each difference.

## Checks

- `people after` is the number of people you know took part, or you can name every person who is missing.
- `rows after` is the same as `people after`.
- The groups have the names and the sizes you planned.
- `differences not in the log` is 0.
- In a spreadsheet, `COUNTIF` does not see capital letters: it counts *Practice* as *practice*. R and Python do not. Use `EXACT`.
- A space after a word cannot be seen in any of the three. It still makes another group.

## Expected answer

`expected/answers.csv` holds what `find_problems` prints for `study_raw.csv` and `assets/rules.csv`; `answers-apply.csv` what `apply_changes` prints with `expected/changes.csv`; `answers-compare.csv` and `answers-compare-log.csv` what `compare_files` prints for the raw and the clean study. In short: 242 rows, 22 problems, 2 rows removed, 20 cells changed, 240 people left. `expected/tests.md` lists the difficult files.

## Reporting

Say how many rows the file had and how many people were left, how many values were corrected and from what, how many could not be corrected and were treated as missing, and whether anybody was taken out and by which rule.

> The file had … rows for … students. … rows had been entered twice and were removed. … values were corrected from the original forms, and … that could not be right were treated as missing.

## Record

Keep the original file, `rules.csv`, `changes.csv` and the clean file, the entry and its version, the program and its version, and the date. The list of changes is the record: with the original, anyone can make the clean file again.

## Connections

- Next: `missing-values`
- Next: `graphs`
- Example: `examples/clean-data/graph-reading/`
