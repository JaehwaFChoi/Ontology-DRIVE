---
name: missing-values
description: Shows who is missing, whether the missing people differ in something known about everyone, and how much the difference between two groups depends on the way missing values are treated (values we have, complete rows only, mean filled in, and a what-if in which the missing did worse). Use before comparing groups when some people have no value of the outcome. Do not use to fill in values for the final analysis; it does not do multiple imputation.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Who is missing, and does it change my result?
  tools: Python, R, Google Sheets, prompts
  units: ANG-012
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How many people have no value of the outcome, are they different from the others, and does the answer change with the way they are treated?

## When to use, when not

Use it when you compare the means of two groups and some people of these groups have no value of the outcome.

Do not use it

- to repair data. It shows how much a decision matters; it does not make the decision;
- as proof that missing values do no harm. No file can show why somebody is missing;
- when a large part of a group is missing, or when the reason for being missing is the outcome itself (the weakest stayed away). Ask a statistician about multiple imputation or a model of the reasons.

## Data needed

A clean CSV file with a header line and one row for each person. An empty cell is a missing value. It needs

- a numeric outcome with some missing values;
- a column with the name of the group;
- a numeric column known for everyone, or nearly everyone, such as a pretest.

## How to run

1. Put the data file beside `missing_values.py` or `missing_values.R`.
2. Change only the lines under `# 1 Settings`: file, outcome, group, the first and the second group, the known column, and `lower_by`. That last one is a what-if: suppose the missing people of the second group would have scored this many points below the mean of their group. Choose a number that would worry you.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- Do not call values "missing at random" because of this output. It cannot show that.
- If the code stops, give the reader its message. Do not work around it.

`missing_values_sheet.csv` holds the same analysis as formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group. The ranges fit the example.

## Output

| Label | Meaning |
|---|---|
| `group 1`, `group 2` | which group is the first and which the second |
| `each difference`, `known column`, `filled in with`, `points lower for the missing of group 2` | how to read the lines below: the direction of every difference, the known column, the value put in for a missing one, and your what-if |
| `missing in each column` | every column of the file with missing values, and how many |
| `people 1` … `percent missing 2` | size of each group and how many have no outcome |
| `missing, all groups` | people without the outcome in the whole file |
| `known mean, outcome there`, `known mean, outcome missing` | mean of the known column for the people with and without the outcome, all groups |
| `…, values we have` | each person with an outcome is used |
| `…, complete rows only` | a person with **any** empty cell in the file is left out |
| `…, mean filled in` | every missing outcome is replaced by the mean of all outcomes |
| `n`, `sd`, `difference`, `95% lower`, `95% upper` | for each of the three ways: people, standard deviation, second mean minus first mean, and its Welch interval |
| `difference, if the missing of group 2 are lower` | the difference if the missing people of the second group had scored `lower_by` points below the mean of their group |

## Checks

- `people 1` and `people 2` are the group sizes you planned.
- `n`, values we have, plus `missing` is the group size.
- If `complete rows only` has far fewer people, look at `missing in each column`: a column that you do not analyze may have cost them.
- With the mean filled in, `sd` must be smaller and the interval narrower. That is the harm it does, not a gain.
- Programs differ without saying so. R's `mean` gives `NA` when a value is missing; `pandas` and a spreadsheet leave it out silently.
- In a spreadsheet, `T.INV.2T` drops the decimals of the degrees of freedom, so the interval can differ a little.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Say how many people of each group had no value and why, as far as you know; how they were treated; and whether another way would have changed the conclusion.

> … of … students in the first group and … of … in the second were absent on the day of the test. The analysis uses the students with a score. Using only students with complete data gave a difference of … points instead of ….

## Record

Keep: the settings, the entry and its version, the program and its version, the date, everything the code printed, the way you chose and when you chose it (before or after you saw the results), and what you rejected and why.

## Connections

- Next: `two-means`
- Example: `examples/missing-values/graph-reading/`
