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

Fix **t2 and t5 first**: as drafted, both would score students wrongly. t1, t4 and t7 have no fault. I checked the keys against the values in the three graphs.

## t1: no fault

## t2: two faults, and one more in a mistake

- **Wrong key.** The key is D, "44", which is Friday's sales. The question asks how many more, and 44 − 24 = 20. **Change the key from D to A.**
- **Missing mistake.** D_why is empty, and D needs one once it is a wrong option. **Add to D_why:** "gives Friday's number and does not subtract".
- **Mistake does not lead to the option.** B_why says "counts the light lines between the bars". Between 24 and 44 there are only 7 light lines (8 counting the one at 44), not 10. You get 10 by counting every grid step, including those at the darker lines, as 1. **Change B_why to:** "counts each grid step as 1".

## t3: two faults

- **Guessable from length.** The key, "On Friday, more lunches were sold than on any of the other four days of that week.", is much the longest and most carefully worded option. **Change B to:** "Friday had the most lunches sold."
- **Mistake does not clearly lead to the option.** D_why says "sees two high bars and not the ones between". The two highest bars are Wednesday and Friday, and seeing those does not suggest that sales rose *every day*. **Change D_why to:** "sees only the first and last bars and not the ones between".

## t4: no fault

## t5: a second option is right

- Bus 1 had more passengers in **both** "Month 5" (36 against 34) and "Month 6" (40 against 36). **Add one word to the stem:** "In which month did Bus 1 **first** have more passengers than Bus 2?" C stays the key, the options stay, and D's mistake ("sees only the end of the lines") now fits.

## t6: two faults in the stem, one in option B

- **Word of the stem comes back in the key.** "growth" appears in the stem and only in A, "Bus 1 had the larger growth".
- **Stem is hard to understand.** "the growth of the two buses" sounds as if the buses themselves grew.
- **One change repairs both:** "What does the graph show about **the passengers on** the two buses?"
- **Mistake does not lead to the option.** B, "Bus 2 will soon be empty.", has the mistake "says more than the data: later months". Extending Bus 2's rising line would not make it empty. **Change "empty" to "full".** This also stops B and D ("Bus 2 lost passengers.") both resting on the idea that Bus 2 is declining.

## t7: no fault

## t8: missing mistake

- D, "South, because its office is older.", has an empty D_why. Nothing in the graph is about age, so no graph-reading mistake leads there, and it is easy to rule out. **Change D to:** "South, because its lower whisker is longer." **D_why:** "judges the spread of the middle half by a whisker". The statement about the whisker is true (12 minutes against 8), so a student could well be drawn to it, but it says nothing about the middle half.
