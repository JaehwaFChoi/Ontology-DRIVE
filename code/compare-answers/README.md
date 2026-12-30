---
name: compare-answers
description: Compares the numbers of several answers to the same question with those of tested code, allowing for rounding, and lists what differs and where the first difference is. Use when two programs, two AIs or two runs of the same AI do not agree, or to check one answer against a known one. Do not use it to decide by majority which answer is right.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Two answers differ. Where do they part?
  tools: Python, R, prompts
  units: ANG-026
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

Which numbers of these answers agree with the key after rounding, which don't, and which comes first?

## When to use, when not

Use it when you have the same results from two or more places: the bank's code, another program, an AI, the same AI on another day.

Do not use it

- to let the answers vote. Five answers can share one mistake, because they share the data and the question;
- without a key that you trust for a reason. Best is tested code on the same file.

## Data needed

A CSV file with one row for each result and one column for each answer:

```
label,tested code,answer A,answer B
n 1,74,74,80
mean 1,11.2568,11.26,10.41
p,2.32632e-05,< .001,< .001
```

- the column `label`, and the key in a column with any name;
- **the results in the order in which an analysis is made:** numbers of people first, then means, then the test. The first difference is then the best place to look;
- an empty cell where an answer does not give the number;
- numbers as the answer printed them. Rounding is allowed for.

## How to run

1. Copy the numbers into the file. Do not round them yourself.
2. Change only the lines under `# 1 Settings`: the file and the name of the key's column.
3. Run the whole script.
4. Go to the first difference and look in this order: the data, the people, the method, the defaults, rounding. `prompts/compare-answers/find-difference.md` asks an AI to go the same way.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from the answers and from what the code printed.
- If the code stops, give the reader its message. Do not work around it.

There is no version for a spreadsheet: a sheet drops the zeros at the end of a number, and with them how far it was rounded.

## Output

| Label | Meaning |
|---|---|
| `labels`, `answers` | number of results and of answers beside the key |
| `answer A, same` | results that agree with the key after rounding |
| `answer A, different`, `answer A, missing` | results that don't agree, and empty cells |
| `answer A, first difference` | the first result that is different or missing, or `none` |
| `df, answer A: 148 (key 140.064)` | one line for every difference |

Two numbers are the *same* when they differ by no more than half a step of the coarser one: 11.26 and 11.2568 are the same, 4.39 and 4.37811 are not. `< .001` agrees with every number below it.

## Checks

- `labels` is the number of rows that you filled in.
- All signs are turned at once? Then the groups were subtracted in the other order. That is a difference in the method, not a mistake in calculation.
- The numbers of people agree and only the degrees of freedom and *p* differ: look for a default, such as the pooled test for Welch's.
- An answer with **no** difference has not been shown to be right. It has the same data and the same question as the key.

## Expected answer

`code/compare-answers/tests/answers.csv` holds the answers for `code/compare-answers/tests/files/answers.csv`: the results of `two-means` beside three answers that we made up. The first took the pooled test, the second counted absent students as zero, the third subtracted the other way round. `code/compare-answers/tests/tests.md` lists the difficult files, and `prompts/compare-answers/tests.md` says how the request did.

## Reporting

If two programs gave different numbers and you know why, one sentence is enough: which program, which default, and which one you report. If you don't know why, don't report yet.

## Record

Keep the file with the answers, what the code printed, the place where the answers part, and the reason you found.
