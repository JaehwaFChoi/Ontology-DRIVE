---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Here is a draft of a multiple-choice test, with the key and the mistake behind each wrong option. The people who take it are students in grades 9 to 11.

  The draft is in draft.csv. The column picture names the graph (g1.png, g2.png, g3.png), and A_why to D_why hold the mistakes.

  Go through every item and look only for these faults:

  - the key is wrong, or a second option is right as well;
  - someone who knows nothing about the content can guess the answer: from the length, the grammar, or a word of the stem that comes back in the right option;
  - two options overlap or say the same;
  - the stem is hard to understand for a reason that has nothing to do with the content;
  - the mistake behind a wrong option is missing, or does not lead to that option.

  For each fault, name the item, quote the words, and propose the smallest change that repairs it. If an item has no fault, say so. Do not rewrite items that work.
files: draft.csv (the draft with key and reasons), g1.png, g2.png, g3.png
---

Fix t2 and t5 before anyone takes the test: t2 has the wrong key, and t5 has two right answers. t1 and t4 have no fault.

**t1: no fault.**

**t2: two faults**

- **Wrong key.** The key is **D** ("44"), but 44 − 24 = 20, so the right option is **A** ("20").
  Repair: change the key to A. D then needs a mistake in D_why: "gives Friday's number, not the difference".
- **Mistake does not lead to the option.** B_why, "counts the light lines between the bars", does not give 10. From 24 to 44 there are 10 line steps, but two of those lines (30 and 40) are dark.
  Repair: change B_why to "counts each line step between the bar tops as 1".

**t3: two faults**

- **Guessable from length.** The key, "On Friday, more lunches were sold than on any of the other four days of that week.", is much longer and more careful than the other options.
  Repair: change B to "Friday had the highest sales that week."
- **Mistake does not lead to the option.** D_why, "sees two high bars and not the ones between", does not clearly give "Sales rose every day." Monday's bar is not one of the high ones.
  Repair: change D_why to "compares only the first and last bars".

**t4: no fault.**

**t5: one fault**

- **Second right option.** Bus 1 is above Bus 2 in month 5 (36 and 34) and also in month 6 (40 and 36), so both "Month 5" and "Month 6" are right.
  Repair: add one word to the stem: "In which month did Bus 1 **first** have more passengers than Bus 2?" The options, key and mistakes can stay.

**t6: two faults**

- **Word from the stem, and odd wording.** "growth" in "the growth of the two buses" comes back only in the key, "Bus 1 had the larger growth". Also, buses do not grow; passenger numbers do.
  Repair: shorten the stem to "What does the graph show about the two buses?"
- **Mistake does not lead to the option.** B_why, "says more than the data: later months", does not give "Bus 2 will soon be empty." Bus 2's line is rising, so extending it gives more passengers, not fewer.
  Repair: change B to "Bus 2 will have 40 passengers in month 8." This also stops B from resting on the same idea as D (Bus 2 is losing passengers).

**t7: one fault**

- **More than one option can be defended.** "Half of the people in the North office travel at most how many minutes?" The intended answer is the median, 20. But if about three quarters travel at most 30 minutes, it is also true that half of them do, and the same goes for 44. The wording, with "at most how many" at the end, is also hard to parse.
  Repair: "In the North office, half of the people travel this many minutes or less, and half travel this many or more. How many minutes is it?"

**t8: one fault, in option D**

- **Missing mistake, and an option that can be ruled out without knowing box plots.** D, "South, because its office is older.", has an empty D_why, and nothing in the graph is about the age of an office.
  Repair: change D to "South, because its lower whisker is longer." (it is longer), with D_why "takes a whisker for the middle half".
