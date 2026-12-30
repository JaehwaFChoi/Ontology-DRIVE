---
name: agreement
description: Compares the codes that two coders, or a coder and an AI, gave to the same answers, with the share of equal codes, Cohen's kappa and its 95% interval, and the counts for every code. Use when each answer has one code from each of two sources and the codes have no order. Do not use for ordered scores, for more than two coders, or to show that codes are right.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Do two people, or a person and an AI, give the same codes?
  tools: Python, R, Google Sheets, prompts
  units: ANG-023
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

How often do two sources give the same answer the same code, and how much of that goes beyond chance?

## When to use, when not

Use it when the same answers were coded twice, each time with **one** code from the same list, and neither coder saw the other's codes.

Do not use it when

- the codes have an order, such as levels from 1 to 4: a near miss then counts for more than a far one, so use a weighted kappa;
- three or more coders are compared at once: compare them two at a time, or use a measure for several coders;
- the two worked together or saw each other's codes: the result would say nothing;
- you want to know whether the codes are **right**. Two coders can agree and both be wrong.

## Data needed

Two CSV files with a header line:

- the codes: a column `id`, and one column for each of the two coders. One row for each answer. An empty cell means that this coder gave no code; the row is then left out;
- the codebook: a column `code` with every code that was allowed. More columns do no harm.

## How to run

1. Put both files beside the script `agreement.py` or `agreement.R`.
2. Change only the lines under `# 1 Settings`: the two file names and the names of the two columns.
3. Run the whole script.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it, and do not correct a code to make it run.

`agreement_sheet.csv` holds the same analysis as formulas for a spreadsheet, without the interval: the codes start in cell A1 of a tab named Codes (`id`, first coder, second coder), and the list of codes stands in E2 and below. The ranges fit the example; change them to your rows.

## Output

| Label | Meaning |
|---|---|
| `first`, `second` | the two columns that were compared |
| `answers in the file` | rows of the file |
| `answers with both codes` | rows used |
| `answers with the same code` | rows on which the two are equal |
| `agreement` | the share of equal codes |
| `agreement by chance` | the share to expect if the two used each code as often as they did, but without looking at the answers |
| `kappa` | how much of the way from chance to perfect agreement was covered: 1 is perfect, 0 is chance |
| `95% lower`, `95% upper` | 95% interval of kappa, for a large number of answers |
| `code …` | how often each used this code, and on how many answers both did |
| `mixed up most` | the two codes that stand against each other most often |

## Checks

- `answers with both codes` is the number of answers you meant to compare.
- Kappa is smaller than `agreement`, unless both are 1.
- The counts of the first coder add up to `answers with both codes`, and so do those of the second.
- Look at the rare codes one by one. Kappa can be high while a code with four answers was missed every time.
- With few answers, or a kappa near 1, the interval is only rough.
- Statistical programs list only the codes that occur. This entry lists every code of the codebook, so that a code nobody used is seen.

## Expected answer

`expected/answers.csv` holds the answers for `two_coders.csv`, the codes of two **simulated** coders. `expected/tests.md` lists the difficult files it was tried on.

## Reporting

Say who coded, how many answers were coded twice and how they were chosen, the share of equal codes, kappa with its interval, and what was done about the answers on which the two differed. Name the codes that did worse than the rest.

> [First] and [second] each coded [n] answers without seeing the other's codes. They gave the same code to …% of them, κ = …, 95% CI […, …]. Differences were most frequent between [code] and [code]; they were settled by ….

Agreement is not proof that the codes are right.

## Record

Keep: both sets of codes as they were first given, the codebook and its version, the entry and its version, the settings, the date, everything the code printed. If a coder was an AI: its name and version, the date, the full request and every run.

## Connections

- Next: `chi-square`
