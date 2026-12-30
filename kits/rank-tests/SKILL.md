---
name: rank-tests
description: Compares groups or paired scores by their ranks, with the Kruskal-Wallis test, the Mann-Whitney test and the Wilcoxon signed-rank test. Use when the outcome is a rating of a few steps, or when a few extreme values would decide a comparison of means. Do not use to rescue a comparison of means that did not come out as hoped, or for categories that have no order.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: How do I compare ratings, or scores with extreme values?
  tools: Python, R, prompts
  units: ANG-011 ANG-017 ANG-018
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Do the values of one group tend to be higher than those of another, or do people tend to move up or down?

## When to use, when not

A short guide:

| Your comparison of means | The test on ranks | Script |
|---|---|---|
| two groups | Mann-Whitney | `rank_groups` |
| three or more groups | Kruskal-Wallis, then Mann-Whitney for the pairs | `rank_groups` |
| two scores of the same people | Wilcoxon signed-rank | `rank_pairs` |
| three or more scores of the same people | Friedman (not in this entry) | |

Use it when the outcome is a rating of a few steps, such as 1 to 5, or when a few extreme values would decide the comparison.

Do not use it when

- the question is how many points two groups differ. A rank test does not say. Large groups with somewhat uneven scores can be compared by their means;
- you have already seen that the comparison of means is not significant. Choose before you look;
- the categories have no order: use `chi-square`.

A rank test is not a test of medians. Two groups with the same median can differ clearly, as in the example.

## Data needed

The same files as for `one-way-anova` (`rank_groups`) and `paired-means` (`rank_pairs`). `rank_groups` needs at least five values in each group, and `rank_pairs` at least ten people whose scores changed.

## How to run

1. Put the data file beside the script `rank_groups` or `rank_pairs` (`.py` or `.R`).
2. Change only the lines under `# 1 Settings`: file, outcome, group and the names of the groups to compare, or the two columns of scores.
3. Run the whole script.

There are no formulas for a spreadsheet: it has no function for these tests.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

## Output

| Label | Meaning |
|---|---|
| `median`, `mean rank` | middle value of each group; mean of the ranks when all values are put in order together |
| `Kruskal-Wallis H`, `df`, `p` | test of all groups at once |
| `chance of higher (2 over 1)` | the chance that a person drawn from group 2 has a higher value than one from group 1, with ties counted as half; .50 means no tendency |
| `Mann-Whitney U (2 over 1)`, `Bonferroni p` | the test of this pair, corrected for the number of pairs |
| `median change`, `went up`, `went down` | in `rank_pairs`: the changes |
| `rank sum up`, `rank sum down` | ranks of the sizes of the changes, added up for each direction |
| `Wilcoxon p` | test of the changes |

A value such as `2.3e-05` means 0.000023.

## Checks

- The programs differ in their defaults. For small samples without ties R gives exact p values; R corrects for continuity in both tests, SciPy only in Mann-Whitney's. This entry uses neither exact p values nor the correction, so both programs agree.
- `went up`, `stayed the same` and `went down` add up to `pairs`. People who stayed the same are not in the test.
- `rank sum up` is the V that R prints; SciPy prints the smaller of the two sums.

## Expected answer

`expected/answers.csv` (groups) and `expected/answers-pairs.csv` (pairs) hold the answers for `study.csv` with the settings in the scripts. `expected/tests.md` lists the difficult files they were tried on.

## Reporting

Name the test and why ranks were used, give the median or the share of each rating for every group, the test with its p, and the chance of a higher value for each pair.

> Because the statement was rated from 1 to 5, we compared ranks. The groups differed, Kruskal-Wallis *H*(…) = …, *p* …. A student from [second] gave a higher rating than one from [first] with a chance of ….

## Record

Keep: your requests, the entry and its version, the settings, the program and its version, the date, everything the code printed, what you chose (ranks and not means, and when you decided it) and what you rejected and why.

## Connections

- Instead: `two-means`, when the question is how many points groups differ
- Instead: `chi-square`, when the categories have no order
- Next: `apa-results`
- Example: `examples/rank-tests/graph-reading/`
