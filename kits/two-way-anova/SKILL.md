---
name: two-way-anova
description: Compares means over two grouping variables at once, such as teaching method and grade, with their interaction, type 2 sums of squares, the other two types beside them and the effect of the first variable inside each group of the second. Use when each person has one score and belongs to one group of each variable, and you ask whether a difference depends on another variable. Do not use for repeated scores of the same people or for an outcome that is a category.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Does the difference between groups depend on a second variable?
  tools: Python, R, Google Sheets, prompts
  units: ANG-017
  version: "1.1"
  tested: "2026-12-30"
---

## Question answered

Does the difference between the groups of one variable depend on the group of another variable?

## When to use, when not

Use it when every person has **one** value of a numeric outcome and belongs to one group of factor a and one group of factor b.

Do not use it when

- there is one grouping variable: use `one-way-anova` or `two-means`;
- one of the two variables is time and the same people are in every group of it;
- the second variable is an amount with many values, such as minutes of practice: use a regression;
- some combinations of the two variables have nobody, or one person, in them.

Decide before you look at the data which second variable you ask about. Trying one variable after another until an interaction appears finds one by chance.

## Data needed

A CSV file with a header line and one row for each person:

- a numeric outcome (an empty cell is a missing value);
- two columns with the names of the groups. Names may be numbers, such as grades 9 to 11; the code treats them as names;
- if there is one, a column `id`. The code stops when an id appears twice.

## How to run

1. Put the data file beside the script `two_way_anova.py` or `two_way_anova.R`.
2. Change only the lines under `# 1 Settings`: file, outcome, the two factors, and the names of all their groups in the order you want.
3. Run the whole script.

`two_way_anova_sheet.csv` holds formulas for a spreadsheet: the data file starts in cell A1 of a tab named Study, sorted by group. It gives the numbers, the means, the spread within cells and the effect of the methods in each grade. It has no F for the interaction: with unequal numbers in the cells a spreadsheet has no function for it. The ranges and names fit the example; change them to yours.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `a 1`, …, `b 1`, … | which name belongs to which number |
| `sums of squares for a and b` | which of the three types the lines `SS`, `F` and `p` of a and b hold |
| `left out` | people without an outcome or a group |
| `n a1 b1`, `mean a1 b1`, `sd a1 b1` | number, mean and standard deviation in the cell of the first group of a and the first of b |
| `F a by b`, `p a by b` | the interaction. **Read this first** |
| `F a`, `F b`, with `SS`, `df`, `p` | each factor after the other one (type 2) |
| `partial eta squared` | the effect's SS divided by itself plus SS within |
| `type 1 F`, `type 3 F` | the same effects under the two other types |
| `F of a in b1`, `p of a in b1` | the groups of a compared inside the first group of b |

A value such as `2.3e-05` means 0.000023.

## Checks

- `df a` is the number of groups of a minus 1, and `df b` the same for b. A `df` of 1 with three groups means that a program has read the names as numbers.
- The `n` of all cells and `left out` add up to the people in the file.
- The three types agree on the interaction, always. With equal numbers in all cells they agree on everything.
- If a program gives another F for a or b, compare it with `type 1` and `type 3` before you look for an error. Python's `anova_lm` and R's `anova` give type 1 unless told otherwise.
- Type 3 needs sum coding of the groups, as in this code. With the usual coding of R or statsmodels, a "type 3" table answers another question.
- p below .05 in one grade and above .05 in another is not an interaction. Only `p a by b` tests that.

## Expected answer

`expected/answers.csv` holds the answers for `study.csv` with the settings in the script. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Name both factors and their groups, give the table of cell means with standard deviations and numbers, then the interaction first: F, both degrees of freedom, p, partial eta squared. Say which type of sums of squares you used.

If there is an interaction, describe how the difference changes from group to group and don't speak of one overall effect. If there is no sign of one, report the two factors, and don't say that the effect is the same everywhere.

> The effect of [a] did [not] clearly depend on [b], *F*(…, …) = …, *p* …, partial η² = ….

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (these two factors, the type of sums of squares) and what you rejected and why.

## Connections

- Assumes: Every combination of groups has people in it (look at: n a1 b1); if not, `one-way-anova`
- Instead: `one-way-anova`, when there is one grouping variable
- Instead: `multiple-regression`, when the second variable is an amount
- Next: `apa-results`
- Example: `examples/two-way-anova/graph-reading/`
