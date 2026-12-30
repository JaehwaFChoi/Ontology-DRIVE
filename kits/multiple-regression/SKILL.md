---
name: multiple-regression
description: Predicts a numeric outcome from a group and one or more numeric predictors together, such as a posttest from teaching method and pretest, with each coefficient, its 95% interval and p value, adjusted group means, a check for overlapping predictors and a check for different slopes. Use when groups are compared at equal values of something measured before, or several predictors are studied at once. Do not use for a yes-or-no outcome, for repeated scores of one person, or to let the program choose the predictors.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Do groups still differ when I compare people who are alike in other ways?
  tools: Python, R, Google Sheets, prompts
  units: ANG-021
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How large is the difference between groups, and the slope of each numeric predictor, when the other predictors in the model stay the same?

## When to use, when not

Use it when every person has **one** value of a numeric outcome, belongs to **one** group, and has values of numeric predictors that you chose **before** looking at the result.

Do not use it when

- you want the program to pick the predictors with small p values: the p values are then no longer true;
- a predictor was measured *after* the groups were formed and may be a result of the group, such as practice time during a course. Holding it constant takes away a part of what the group did;
- the outcome has two values: use `logistic-regression`;
- one person has several rows, or whole classes were assigned to a group;
- the slopes differ between the groups: there is then no single difference between them. Describe it for several values of the predictor.

## Data needed

A CSV file with a header line and one row for each person: a numeric outcome, a column with the name of the group, and any number of numeric predictors. An empty cell is a missing value; a row with a missing value in any column that is used is left out. If there is a column `id`, the code stops when an id appears twice.

## How to run

1. Put the data file beside the script `multiple_regression.py` or `multiple_regression.R`.
2. Change only the lines under `# 1 Settings`:
   - `file`, `outcome`, `group`;
   - `reference`: the group with which the others are compared;
   - `numbers`: the numeric predictors, separated by commas; `""` for none;
   - `same_rows_as`: columns that must also have a value, although they are not in the model. Fill it in when you compare two models, so that both use the same people.
3. Run the whole script and look at `residuals.png`.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

Python draws the plot with matplotlib, because the conditions of the analysis are checked on it. `multiple_regression_sheet.csv` holds the main calculation for a spreadsheet. It needs a tab named Model that has no empty cells: id, group, outcome and pretest in columns A to D, complete rows only. `LINEST` returns the coefficients in reverse order, last column first.

## Output

| Label | Meaning |
|---|---|
| `outcome`, `predictor 1`, `predictor 2` … | what is predicted, and what the numbers 1, 2 … below stand for |
| `rows in the file`, `rows left out`, `n` | all rows, rows with a missing value, rows used |
| `b 0` | the prediction for the reference group when every numeric predictor is zero |
| `b 1`, `b 2` … | difference between a group and the reference group, or the slope of a numeric predictor, with the other predictors held constant |
| `standard error …`, `95% lower …`, `95% upper …`, `t …`, `p …` | how precisely each is known, and its test |
| `df` | degrees of freedom of every t |
| `R squared`, `adjusted R squared` | share of the variance the model accounts for, and the same with a penalty for each predictor |
| `typical residual` | typical distance of a person from the prediction |
| `F for the groups`, `df for the groups`, `p for the groups` | test of all groups together. It does not depend on the reference group |
| `n of …`, `adjusted mean of …` | size of each group, and its predicted mean when every numeric predictor has its mean |
| `VIF of …` | overlap of a predictor with the others; 1 is none |
| `F for different slopes`, `p for different slopes` | test of whether the slopes of the numeric predictors differ between the groups |
| `largest Cook's distance` | the largest pull of one person |

## Checks

- `reference` is the group you meant. Another one changes `b 0` and the group coefficients, but not `F for the groups`, `R squared` or the adjusted means.
- The number of predictors for the group is the number of groups minus one. If a group variable gave one slope, it was read as a number.
- The difference of two adjusted means is the coefficient between them.
- Two models are compared only when `n` is the same: use `same_rows_as`.
- `VIF` far above 1 means that two predictors say nearly the same; their coefficients then have wide intervals.
- With a small `p for different slopes`, do not report one difference between the groups as if it held for everyone.
- `residuals.png` shows no curve and no fan.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the other models and the difficult files it was tried on.

## Reporting

Say which predictors were in the model, who chose them, when and why. Give *b* with its interval, t, degrees of freedom and p for the coefficients your question is about, *R*², the reference group, the adjusted means, and every other model you tried.

> With [pretest] held constant, students taught with [group] scored … points [higher, lower] than students taught with [reference], 95% CI […, …], *t*(…) = …, *p* …. The model accounted for …% of the variance.

## Record

Keep: your requests, the entry and its version, the settings of **every** model you ran, the program and its version, the date, everything the code printed, who chose the model, and what you rejected and why.

## Connections

- Assumes: The slopes are the same in all groups (look at: p for different slopes)
- Assumes: Predictors do not say the same thing twice (look at: VIF of pretest)
- Instead: `logistic-regression`, when the outcome has two values
- Next: `apa-results`
- Example: `examples/multiple-regression/graph-reading/`
