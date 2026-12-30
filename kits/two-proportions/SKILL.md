---
name: two-proportions
description: Compares the share of people with a certain answer, such as passed, between two groups, with the difference, its 95% interval, the z test, the version with a continuity correction and Fisher's exact test. Use when the outcome has two values and each person belongs to one of two groups. Do not use for three or more groups or answers, for means, or when the same people answered twice.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How much do two groups differ in the share who passed?
  tools: Python, R, Google Sheets, prompts
  units: ANG-019
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How large is the difference between two proportions, and how precisely do we know it?

## When to use, when not

Use it when every person gave **one** of two answers and belongs to **one** of two groups.

Do not use it when

- there are three or more groups, or three or more answers: use `chi-square`;
- the same people answered twice, before and after: the two answers belong together, and this test does not know it;
- the yes or no was made from a score, such as passed from a test score, and you have the score. The comparison of the means tells more: use `two-means`. Compare the shares as well if the pass mark matters in itself.

## Data needed

A CSV file with a header line and one row for each person: a column with the answer, two different values, and a column with the group. An empty cell is a missing value. If there is a column `id`, the code stops when an id appears twice.

If you only have the four counts, use the formulas of the spreadsheet from cell T2 on.

## How to run

1. Put the data file beside the script `two_proportions.py` or `two_proportions.R`.
2. Change only the lines under `# 1 Settings`: file, the column of the outcome, the answer to count, the group column, and the names of the first and the second group.
3. Run the whole script.

`two_proportions_sheet.csv` holds formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group.  The ranges and names fit the example; change them to yours.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `group 1`, `group 2`, `counted answer` | what is compared |
| `n`, `missing`, `count`, `proportion` | people with an answer, without one, with the counted answer, and their share |
| `difference (2 - 1)`, `95% lower`, `95% upper` | second share minus first, with its interval. **Report these** |
| `z`, `p` | the test of no difference, without a correction |
| `z squared` | the same number as the chi-square of the 2 by 2 table |
| `corrected z squared`, `corrected p` | the same test with the continuity correction |
| `Fisher p` | exact test, for small counts |
| `smallest count` | the smallest of the four counts |
| `ratio (2 / 1)` | second share divided by the first |

A value such as `2.3e-05` means 0.000023.

## Checks

- `count` divided by `n` is the `proportion`, and `n` leaves out the missing.
- If a program gives the corrected value, it has applied the continuity correction: R's `prop.test` and `chisq.test` do for a 2 by 2 table, and so does SciPy's `chi2_contingency`. `proportions_ztest` in statsmodels does not.
- If `smallest count` is under 5, report Fisher's test, and don't trust the interval.
- The interval uses each group's own share, and the test one share for both. In rare cases near the border the two disagree.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Give both shares with their counts, the difference in percentage points with its interval, and the test. Say whether a correction was used.

> Of the students taught with [second], … of … (…%) passed, against … of … (…%) with [first], a difference of … percentage points, 95% CI […, …], *z* = …, *p* ….

Write *percentage points* for the difference. Percent would mean the ratio.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (this comparison, with or without the correction) and what you rejected and why.

## Connections

- Assumes: Counts are not too small (look at: smallest count)
- Instead: `chi-square`, when there are three or more groups or answers
- Instead: `two-means`, when the yes or no was made from a score
- Next: `apa-results`
- Example: `examples/two-proportions/graph-reading/`
