---
name: one-way-anova
description: Compares the means of three or more separate groups with a one-way analysis of variance, Tukey's intervals for every pair, one comparison planned in advance, Welch's F and Levene's test. Use when each person has one score and belongs to one of at least three groups. Do not use for two groups, for the same people measured several times, for two grouping variables at once, or for an outcome that is a category.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Which of three or more groups differ in their means?
  tools: Python, R, Google Sheets, prompts
  units: ANG-017
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

Do the means of three or more groups differ, which of them differ, and by how much?

## When to use, when not

Use it when every person has **one** value of a numeric outcome and belongs to **one** of three or more groups.

Do not use it when

- there are only two groups, or the only question is about two groups chosen in advance and the others don't matter: use `two-means`;
- the same people were measured several times: use `repeated-measures`;
- a second variable, such as the grade, may change the difference: use `two-way-anova`;
- the groups are steps of an amount, such as 0, 10 and 20 minutes, and the question is about the trend: consider a regression;
- the outcome is a category: use `chi-square`;
- whole classes, not single persons, were given a method: the people in one class are alike, and this test does not know it.

## Data needed

A CSV file with a header line and one row for each person:

- a numeric outcome (an empty cell is a missing value);
- a column with the name of the group. Names may be numbers; the code treats them as names;
- if there is one, a column `id`. The code stops when an id appears twice.

## How to run

1. Put the data file beside the script `one_way_anova.py` or `one_way_anova.R`.
2. Change only the lines under `# 1 Settings`: file, outcome, group, the names of **all** groups in the order you want, and the two groups of the comparison you planned before you saw the data. If you planned none, write `""` twice.
3. Run the whole script.

`one_way_anova_sheet.csv` holds formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group. It has no Tukey test; it gives Bonferroni's correction for the pairs instead. The ranges and names fit the example; change them to yours.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `group 1`, `group 2`, … | which name belongs to which number |
| `n`, `missing`, `mean`, `sd` | people with a value, people without one, mean and standard deviation of each group |
| `SS between`, `SS within` | squared distances of the group means from the mean of all, and of the scores from their own group mean |
| `df`, `MS` | degrees of freedom, and each SS divided by its df |
| `F`, `p` | MS between divided by MS within, and its test |
| `eta squared`, `omega squared` | share of the variation that goes with the groups; omega squared corrects for chance |
| `Levene F`, `Levene p` | test of equal spreads, with distances from the group mean |
| `Welch F`, `Welch df within`, `Welch p` | the test that allows different spreads. Its first df is `df between` |
| `difference (2 - 1)`, … | mean of the second named group minus the mean of the first |
| `Tukey lower`, `Tukey upper`, `Tukey p` | 95% interval and p, corrected for looking at every pair |
| `planned …` | the one comparison named in the settings, second minus first, not corrected |

A value such as `2.3e-05` means 0.000023.

## Checks

- The groups and their order are the ones you meant, and `n` plus `missing` is the size of each group as you know it.
- `df between` is the number of groups minus 1. If it is 1 with three groups, a program has read the names as numbers.
- `df within` is the number of people used minus the number of groups.
- `F` is `MS between` divided by `MS within`.
- A Tukey interval that leaves out 0 goes with a Tukey p below .05.
- If `F` and `Welch F` lead to different conclusions, the spreads matter: report Welch's.
- Python's `levene` measures distances from the median unless told otherwise. This entry uses the mean in both programs.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Give the means and standard deviations of all groups, F with both degrees of freedom, p, and an effect size. Then the planned comparison, called planned, or all pairs with Tukey's intervals, also those that do not differ. Never only the pairs that came out significant.

> The posttest differed among the groups, *F*(…, …) = …, *p* …, η² = …. As planned, we compared [second] with [first]: … points, 95% CI […, …], *t*(…) = …, *p* …. In Tukey's comparisons of all pairs, ….

A difference between groups is an effect of the method only if people were assigned to the groups at random.

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (this analysis, the planned comparison or Tukey) and what you rejected and why.

## Connections

- Assumes: Similar spreads in all groups (look at: Levene p)
- Assumes: Each person appears once (look at: design); if not, `repeated-measures`
- Instead: `two-means`, when only two groups matter
- Instead: `repeated-measures`, when the same people were measured several times
- Instead: `two-way-anova`, when a second variable may change the difference
- Instead: `chi-square`, when the outcome is a category
- Next: `apa-results`
- Example: `examples/one-way-anova/graph-reading/`
