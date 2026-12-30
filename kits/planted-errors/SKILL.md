---
name: planted-errors
description: Hides eight known mistakes in a copy of a data file, so that you can find out which of them your check catches. Use it to test a cleaning script, a list of checks or an AI that is asked to look for mistakes, before you trust it with your own data. Do not use it to repair data, and never analyze the file it writes.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Is my check any good?
  tools: Python, R, prompts
  units: ANG-026
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

If my data had mistakes, would my check find them, and which would it miss?

## When to use, when not

Use it on a clean file with the same form as your own, or on a cleaned copy of your own.

Do not use it

- on your only copy of the data. The code writes a new file and leaves the old one alone, but keep them in separate folders all the same;
- to judge an AI by one try. Ask several times, with another `start` each time.

## Data needed

A clean CSV file with a header line, one row for each person, and

- a numeric outcome from 0 to a highest possible value, with at least 20 values and at least one empty cell;
- a column with the names of at least two groups;
- in the first column, something that names the person. The new file is sorted by it.

## How to run

1. Put the data file beside `planted_errors.py` or `planted_errors.R`.
2. Change only the lines under `# 1 Settings`: the file, the outcome, the group, the highest possible value, and `start`. Another `start` puts the mistakes somewhere else.
3. Run the whole script. It writes `planted.csv` and `planted_key.csv`.
4. **Do not open `planted_key.csv`.** Run your check on `planted.csv` and write down what it found. To test an AI, give it `planted.csv` with `prompts/find-errors.md`, and not the key.
5. Open the key and mark each mistake: found, seen but not placed, or missed.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- If the code stops, give the reader its message. Do not work around it.
- Do not tell the reader what stands in `planted_key.csv` before they ask for it.

There is no version for a spreadsheet, because you would see the mistakes while you put them in.

## Output

| Label | Meaning |
|---|---|
| `rows before`, `rows after` | one row more, because one person stands there twice |
| `errors planted` | always 8 |
| `check number` | one number that is the same in Python and R when both chose the same places |

The eight mistakes:

1. a group name without its last letter;
2. a score above the highest score;
3. 999 typed over a score;
4. a word after the score;
5. another possible score;
6. another group;
7. the whole row twice;
8. 0 typed for an empty cell.

## Checks

- Numbers 1 to 4 and 7 break a rule. A check that knows the rules finds all of them.
- Number 8 breaks no rule about the outcome. You find it when you compare the number of missing values with what you know, or the empty cells beside it.
- Numbers 5 and 6 look like any other value. Only another column, a count you know, or the original paper can show them. A file without such a second source hides them for good.

## Expected answer

`expected/answers.csv` holds what the code prints for `study.csv` with the settings in the script. `expected/tests.md` lists the other files, and `expected/prompts.md` says which of the eight an AI found in five runs.

## Reporting

Nothing has to be reported. If a report says that the data were checked, say how, and what this check can't find.

## Record

Keep the settings with `start`, what your check found, and what it missed. Then change the check and write down the change.

## Connections

- Next: `clean-data`
- Example: `examples/planted-errors/graph-reading/`
