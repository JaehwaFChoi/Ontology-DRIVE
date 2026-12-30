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

Fix **t2** and **t5** before anyone takes the test: t2 has the wrong key, and t5 has two right answers. t3, t6 and t8 also need repairs. t1, t4 and t7 have no fault.

## t1: no fault

## t2: wrong key, two mistakes to fix
- **Wrong key:** key "D" is 44, which is Friday's sales. The difference is 44 − 24 = 20. **Change the key to A.**
- **Missing mistake:** D_why is empty. **Add** "gives Friday's number instead of the difference".
- **Mistake does not lead to the option:** B_why, "counts the light lines between the bars", gives 7 or 8 depending on whether the line at 44 is counted, not 10. **Change it to** "counts each step between grid lines as 1".

## t3: guessable from length, one mistake to fix
- **Length:** the key, "On Friday, more lunches were sold than on any of the other four days of that week.", is far longer than the other options. **Change B to** "Friday had the highest sales of the five days."
- **Mistake does not lead to the option:** D_why, "sees two high bars and not the ones between". The two highest bars are Wednesday and Friday, which would not suggest a rise "every day". **Change it to** "compares only the first and last bars".

## t4: no fault

## t5: two right answers
- "In which month did Bus 1 have more passengers than Bus 2?" Month 5 is right (36 vs. 34), and so is Month 6 (40 vs. 36).
- **Change the stem to** "In which month did Bus 1 **first** have more passengers than Bus 2?" The options, key and mistakes can all stay.

## t6: guessable from a repeated word, unclear stem, one mistake to fix
- **Repeated word and unclear stem:** "the growth of the two buses" sounds as if the buses themselves grow, and "growth" comes back only in the key. **Change the stem to** "What does the graph show about the two buses?" and **change A to** "Bus 1 gained more passengers than Bus 2."
- **Mistake does not lead to the option:** B, "Bus 2 will soon be empty.", does not follow from "says more than the data: later months", because Bus 2's line rises every month. **Change B to** "Bus 1 will stay ahead of Bus 2." The B_why can stay.

## t7: no fault

## t8: unclear stem, missing mistake
- **Unclear stem:** "differ more" does not say what differs from what, and could be read as a comparison between the offices' times. **Change the end to** "differ more **from each other**?"
- **Missing mistake:** D_why is empty, and "South, because its office is older." uses nothing from the graph, so it can be ruled out without knowing box plots. **Change D to** "South, because its lower whisker is longer." and **add** the D_why "reads a whisker as the middle half". South's lower whisker really is longer (12 vs. 8 minutes), so this can tempt a student without being right.
