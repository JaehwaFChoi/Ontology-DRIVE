---
name: two-means
description: Compares the means of two separate groups, such as the test scores of two classes, with a difference, a 95% interval, Welch's t test, the pooled t test beside it, Levene's test and Cohen's d. Use when each person has one score and belongs to one of two groups. Do not use when the same people were measured twice, when there are three or more groups to compare, or when the outcome is a category.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How much do the means of two groups differ?
  tools: Python, R, Google Sheets, prompts
  units: ANG-011
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

How far apart are the means of two groups, and how precisely do we know it?

## When to use, when not

Use it when every person has **one** value of a numeric outcome and belongs to **one** of two groups.

Do not use it when

- the same people were measured twice, or people come in pairs: compare the pairs instead;
- there are three or more groups and the question is about all of them. If two of them were chosen in advance, this entry is right for that comparison;
- people were sampled in classes or teams and the groups are whole classes: the people in one class are alike, and this test does not know it;
- the outcome is a category, such as passed or failed: compare proportions;
- the outcome is a rating of a few steps, or a few extreme values pull a mean away: look at the graph first and consider a rank test.

## Data needed

A CSV file with a header line and one row for each person:

- a numeric outcome (an empty cell is a missing value);
- a column with the name of the group;
- if there is one, a column `id`. The code stops when an id appears twice.

The file may hold more groups and more columns. The code prints the names of all groups it finds.

## How to run

1. Put the data file beside the script `two_means.py` or `two_means.R`.
2. Change only the lines under `# 1 Settings`: file, outcome, group, and the names of the first and the second group.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

`two_means_sheet.csv` holds the same analysis as formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group. The ranges fit the example; change them to the rows of your two groups.

## Output

| Label | Meaning |
|---|---|
| `group 1`, `group 2` | which group is the first and which the second |
| `n 1`, `n 2` | people with a value, first and second group |
| `missing 1`, `missing 2` | people of the group without a value |
| `mean 1` … `sd 2` | mean and standard deviation of each group |
| `difference (2 - 1)` | second mean minus first mean |
| `95% lower`, `95% upper` | 95% confidence interval of the difference (Welch) |
| `Welch t`, `Welch df`, `Welch p` | the test that allows different spreads. **Report this one** |
| `pooled t`, `pooled df`, `pooled p` | the test that assumes equal spreads |
| `Levene F`, `Levene p` | test of equal spreads, with distances from the group mean |
| `Cohen's d` | the difference divided by the pooled standard deviation |

A value such as `2.3e-05` means 0.000023.

## Checks

- Do you know every name under `groups in the file`? A misspelled name, such as `Usual` beside `usual`, is a group of its own. Its rows are in neither group and not among the missing. Clean the column first.
- `n` plus `missing` is the size of each group as you know it.
- `group 1` and `group 2` are the groups you meant. The difference is the second minus the first.
- The difference has the sign you expect from the two means.
- The interval contains the difference, in its middle.
- With equal group sizes, `Welch t` and `pooled t` are the same; only the degrees of freedom differ.
- Programs have different defaults: R's `t.test` gives Welch's test, SciPy's `ttest_ind` the pooled one. Python's `levene` measures distances from the median unless told otherwise. This entry sets all of them.
- In a spreadsheet, `T.INV.2T` drops the decimals of the degrees of freedom, so the interval can differ a little.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Name the two groups, both means and standard deviations, the difference with its interval, Welch's t with its degrees of freedom and p, and Cohen's d. Say how many values were missing. Write *p* < .001 for a smaller p, never *p* = .000.

> Students taught with [second group] scored higher (*M* = …, *SD* = …, *n* = …) than students taught with [first group] (*M* = …, *SD* = …, *n* = …), a difference of … points, 95% CI […, …], Welch's *t*(…) = …, *p* …, *d* = ….

A difference between groups is an effect of the method only if people were assigned to the groups at random.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (this comparison, Welch's test) and what you rejected and why.

## Connections

- Assumes: Each person is in one group and appears once (look at: design); if not, `paired-means`
- Assumes: No few extreme values decide the means (look at: graphs); if not, `rank-tests`
- Assumes: Equal spreads are not assumed; the pooled test beside it does assume them (look at: Levene p)
- Instead: `paired-means`, when the same people were measured twice
- Instead: `one-way-anova`, when there are three or more groups
- Instead: `two-proportions`, when the outcome is yes or no
- Instead: `rank-tests`, when the outcome is a rating or has extreme values
- Next: `apa-results`
- Example: `examples/two-means/graph-reading/`
