---
name: chi-square
description: Tests whether two categorical variables are related, such as teaching method and passing, with the table of counts, row percentages, expected counts, Cramer's V, adjusted residuals and corrected comparisons of the rows. Use when each person falls into one category of each variable. Do not use for means, for percentages without their counts, or when one person is counted more than once.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Are two categorical variables related?
  tools: Python, R, Google Sheets, prompts
  units: ANG-019
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Does the share of each answer differ between the groups, and in which cells of the table?

## When to use, when not

Use it when every person falls into **one** category of the first variable and **one** of the second.

Do not use it when

- a person can be counted twice, for example with several answers to one question;
- you have only percentages. The test needs the counts;
- one variable is a score. Compare its means instead of cutting it into groups;
- the categories have an order that is part of the question: a rank test or a trend test uses the order, and this one doesn't;
- many expected counts are under 5 (see *Checks*).

## Data needed

A CSV file with a header line and one row for each person, with two columns of categories. Categories may be written as numbers; the code treats them as names. An empty cell is a missing value. If there is a column `id`, the code stops when an id appears twice.

## How to run

1. Put the data file beside the script `chi_square.py` or `chi_square.R`.
2. Change only the lines under `# 1 Settings`: file, the variable for the rows and the names of its categories in the order you want, and the same for the columns. Put the groups you compare in the rows.
3. Run the whole script.

`chi_square_sheet.csv` holds formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group.  The ranges and names fit the example; change them to yours.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `row 1`, …, `column 1`, … | which category belongs to which number |
| `n`, `left out` | people in the table, and with a missing value |
| `count r1 c1`, `percent of row r1 c1` | people in the cell, and their share of the row |
| `expected r1 c1` | the count if the rows had the same shares |
| `adjusted residual r1 c1` | how far the count is from the expected one, in standard units; beyond about 2 or −2 is more than chance usually gives in one cell |
| `smallest expected count`, `expected counts under 5` | for the check of the condition |
| `chi-square`, `df`, `p` | the test, without a correction |
| `Cramer's V` | strength, from 0 to 1 |
| `corrected chi-square`, `corrected p`, `Fisher p` | for a 2 by 2 table only |
| `chi-square (rows 1 and 2)`, `Bonferroni p` | two rows compared, corrected for the number of pairs |

A value such as `2.3e-05` means 0.000023.

## Checks

- The counts and `left out` add up to the people in the file.
- The percentages of a row add up to 100. If the columns do instead, the table was read the other way round.
- `df` is the number of rows minus 1, times the number of columns minus 1.
- A common rule asks for at least 5 expected in four of five cells and at least 1 in every cell. If it fails, join categories that belong together for a reason, or use an exact test.
- R and SciPy correct for continuity only in a 2 by 2 table. This entry prints both values there.
- Chi-square and p don't change when rows and columns are swapped. The percentages do.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Give the table with counts and row percentages, chi-square with its degrees of freedom and the number of people, p, and Cramer's V. Then say where the difference is, from the residuals or the corrected comparisons.

> The share who passed depended on the method, χ²(…, *N* = …) = …, *p* …, *V* = …: …% with [first], …% with [second] and …% with [third].

A relation between two variables is an effect only if people were assigned to the groups at random.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (this test, the comparisons after it) and what you rejected and why.

## Connections

- Assumes: At least 5 expected in most cells (look at: smallest expected count)
- Assumes: Each person is counted once (look at: design)
- Instead: `rank-tests`, when the categories have an order
- Instead: `one-way-anova`, when one variable is a score
- Next: `apa-results`
- Example: `examples/chi-square/graph-reading/`
