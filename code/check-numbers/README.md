---
name: check-numbers
description: Finds every number of a results text in the printed output it should come from, and says which ones are not there or have the other sign. Use before you hand in a report, after any change to the text or the analysis, or when an AI wrote or corrected a sentence with numbers. Do not use it to decide whether an analysis was right, or for numbers written as words.
license: Text, prompts and forms CC BY-NC 4.0; code, also code inside text, MIT. See LICENSE.md of Ontology-DRIVE
metadata:
  question: Does every number in my report stand in the output?
  tools: Python, R, prompts
  units: ANG-024 ANG-026
  version: "1.0"
  tested: "2026-12-30"
---

## Question answered

For each number in my text: which line of the output does it come from, and is it correctly rounded?

## When to use, when not

Use it for every text with results. It takes a minute, and it finds slips that nobody sees when reading: swapped digits, a lost minus sign, a number from an older run.

Do not use it

- as proof that a sentence is right. The code compares numbers. It can't know that you wrote the mean of one group beside the name of the other. For this there is the second step;
- for numbers that stand in words ("nearly three points", "two thirds");
- for output that does not end each line with a label, a colon and a number. The entries of the bank print that way.

## Data needed

- `report.txt`: your text, saved as plain text. A line is a paragraph or a sentence, as you like.
- one or more files with what the code printed, one result on a line: `mean 1: 11.2568`.

## How to run

1. Put the text and the output files beside `check_numbers.py` or `check_numbers.R`.
2. Change only the lines under `# 1 Settings`: the name of the text, the names of the output files, and the numbers to skip, such as the 95 of a 95% interval.
3. Run the whole script and look at every line that says `NOT FOUND` or `OTHER SIGN`.
4. **Then read the other lines too.** Each names the results that fit the number. Is it the result that your sentence talks about?
5. If you like, send text and output with `prompts/check-numbers/trace-numbers.md` to an AI. It reads the words around a number, which the code does not.

For an AI that runs this entry:

- Use this code. Do not write your own version, and change nothing below the settings.
- Copy numbers only from what the code printed.
- If the code stops, give the reader its message. Do not work around it.
- Do not change the report.

There is no version for a spreadsheet: the work is done on words, not on columns of numbers.

## Output

| Label | Meaning |
|---|---|
| `4. 14.04 (line 2): mean 2` | the fourth number of the text, the line it stands in, and every result that rounds to it |
| `NOT FOUND` | no result rounds to this number |
| `OTHER SIGN; …` | a result fits only with a plus instead of a minus, or the reverse |
| `numbers checked` | numbers found in the text, without the skipped ones |
| `found`, `found with the other sign`, `not found` | how many of each |

`< .001` fits every *p* value below it. A number with a percent sign fits a result such as 0.61 too. With several output files, the name of the file stands behind the label.

## Checks

- A number that is `NOT FOUND` is not always wrong. The number of people assigned, a year or the length of the test may come from your plan and not from the output. Write down where it comes from.
- A small whole number such as 4 fits many results by chance. Those lines tell you little.
- Two results can round to the same number, or lie so near that a wrong one looks right. In the example, 4.39 is found: it is the *t* of the pooled test, and the sentence calls it Welch's.

## Expected answer

`code/check-numbers/tests/answers.csv` holds the answers for `code/check-numbers/tests/files/report.txt`, a text with three planted mistakes: a standard deviation with swapped digits, a minus sign, and the *t* of the wrong test. The code reports the first two. The third stands in its list with the label `pooled t`, for you to see. `code/check-numbers/tests/tests.md` lists the difficult files, and `prompts/check-numbers/tests.md` says how the request did.

## Reporting

Nothing has to be reported. If you want to: "Every number in the results was compared with the stored output by code."

## Record

Keep the output files that the report rests on. Note the date of the check and each number that comes from somewhere else, with its source. Check again after the last change to the text.
