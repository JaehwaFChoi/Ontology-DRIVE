# Decisions and changes

## Version 1.1, 2026-12-30

Weak spots of version 1.0 that an AI or a second reader found, not our tests. All tests had passed.

- **Day and letter.** With `difference`, the days changed places in every second item, and the order of the options repeated after twelve items. So the right answer was never A when Friday was the higher day. Now the days also change places after every twelve items, and the twelve orders stand in another sequence. Found in `expected/runs/explain-code-4.md`.
- **Always the second smallest.** With the mistakes "half", "sum" and "higher bar", the right answer to *how many more* was the second smallest option in every item. Now the lower bar replaces one of them in every second group of four items. The script prints how often the right answer is the smallest, second smallest, second largest and largest option. Found in `expected/runs/write-model-3.md` and `-5.md`; `-2.md` and `-4.md` saw that it is always one of the two smallest.
- **Two ways to one number.** Pairs in which the lower bar equals the right answer (one bar twice the other), or in which two mistakes give the same number (one bar three times the other), are now left out.
- **Options nobody believes.** The sum of two bars often lay above the top of the axis, and on an axis with large steps the number of light lines was tiny beside the right answer. Such options are no longer offered (`axis_top`). All five runs of `write-model` had advised to leave out sums above the axis.
- **Two mistakes, one name.** In `times`, the mistake that was also called `scale-step` is another one: it reads each bar wrongly. It is now `line-as-one`.

Still open: the right answer to *how many more* is never the largest option, because the higher bar is always among the options. In `times`, the right answer is always the second smallest.

The stored runs of `explain-code` were made with the script of version 1.0; the script is in the request at the top of each run.

## Sources

The items, stories and graphs were written for this entry. No published item was used.
