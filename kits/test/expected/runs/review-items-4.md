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

I checked all eight items against the three graphs. **t1, t4 and t7 have none of these faults.** The other five need a repair, and t2 and t5 are the urgent ones because they would be scored wrongly.

**t1: no fault.**

**t2: the key is wrong, and one mistake is missing.**
- Key "D" is 44, which is Friday's value. The difference is 44 − 24 = 20, which is option A.
- D ("44") has an empty D_why.
- Repair: change the key to **A**, and set D_why to "gives Friday's number instead of the difference".

**t3: the right option can be guessed from its length, and one mistake does not fit.**
- B, "On Friday, more lunches were sold than on any of the other four days of that week.", is far longer and more careful than the other options.
- Repair: change B to **"The most lunches were sold on Friday."**
- D, "Sales rose every day.", has the mistake "sees two high bars and not the ones between". The two highest bars are Wednesday and Friday, and seeing only those does not suggest a rise *every day*.
- Repair: change D_why to **"compares only Monday and Friday and not the days between"**.

**t4: no fault.**

**t5: two options are right.**
- "In which month did Bus 1 have more passengers than Bus 2?" is true for Month 5 (36 against 34) and Month 6 (40 against 36).
- Repair: add one word, **"In which month did Bus 1 first have more passengers than Bus 2?"** The key stays C, and D's mistake still works.

**t6: a stem word gives away the answer, the stem is awkward, and one mistake does not fit.**
- "growth" in the stem comes back only in the right option, A ("the larger growth"). "the growth of the two buses" also reads as if the buses themselves grew.
- Repair: change the stem to **"What does the graph show about the two buses?"**
- B, "Bus 2 will soon be empty.", has the mistake "says more than the data: later months". Extending Bus 2's line goes *up*, so this does not lead to "empty".
- Repair: change B to **"Bus 1 will keep gaining passengers."** B_why can stay as it is.

**t7: no fault.**

**t8: one mistake is missing.**
- D, "South, because its office is older.", has an empty D_why. Nothing in the graph leads to it, so students can rule it out without knowing anything about box plots.
- Repair: change D to **"South, because its box reaches higher."**, and set D_why to "takes the top of the box for its length".
