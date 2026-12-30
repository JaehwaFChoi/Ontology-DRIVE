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

I checked all eight items against the three graphs. **t1 and t4 have no fault.** The other six need a repair, and **t2 and t5 must be fixed before use**: t2 has the wrong key and t5 has two right answers.

### t1: no fault

### t2: wrong key, one mistake that gives a different number, one missing

- **Wrong key:** the key is **D** ("44"), but 44 − 24 = 20.
  **Repair:** change the key to **A**.
- **B_why does not lead to 10:** "counts the light lines between the bars". From Tuesday's height to Friday's there are 8 light lines, because the dark lines at 30 and 40 are not counted. You get 10 only by counting every step between lines.
  **Repair:** "counts each step between grid lines as 1".
- **Missing mistake:** once A is the key, **D** ("44") has none.
  **Repair:** D_why = "reads Friday's bar and does not subtract".

### t3: key guessable from length, one weak mistake

- **Length:** the key, "On Friday, more lunches were sold than on any of the other four days of that week.", is far longer and more careful than the other options.
  **Repair:** B = "Friday had the highest sales that week."
- **D_why does not lead well to D:** "sees two high bars and not the ones between" does not explain "Sales rose **every day**". The two highest bars are Wednesday and Friday, which says little about every day.
  **Repair:** "compares only the first and last bars and not the ones between".

### t4: no fault

### t5: two right answers

- Bus 1 is above Bus 2 in month 5 (36 and 34) **and** in month 6 (40 and 36), so both "Month 5" and "Month 6" are right.
  **Repair:** add one word to the stem: "In which month did Bus 1 **first** have more passengers than Bus 2?" The key stays C, and D becomes wrong for the reason you already give.

### t6: unclear stem, clue word, overlap, mistake that does not fit

- **Stem:** "the growth of the two buses". Buses do not grow; you mean their passenger numbers.
  **Repair:** "What does the graph show about the passengers on the two buses?"
- **Clue word:** "growth" in the stem comes back only in the key, "Bus 1 had the larger **growth**". The new stem removes this clue, but "growth" should also leave the key, so that it says plainly what grew.
  **Repair:** A = "Bus 1 gained more passengers than Bus 2 over the six months."
- **Overlap:** "Bus 2 will soon be empty." and "Bus 2 lost passengers." both say that Bus 2 is declining.
- **B_why does not lead to B:** "says more than the data: later months". Extending Bus 2's rising line does not give "empty".
  **Repair for both:** B = "Bus 1 will keep gaining faster than Bus 2." Keep B_why.

### t7: stem hard to understand

- "Half of the people in the North office travel **at most how many minutes?**" The word order is awkward. Read literally, it also allows more than one answer: if half travel at most 20 minutes, it is also true that half travel at most 30.
  **Repair:** "In the North office, what travel time divides the people into a shorter half and a longer half?"
  If you expect students to know the term, "What is the median travel time in the North office?" is shorter, but it also tests the word "median".

### t8: one option is a giveaway and has no mistake behind it

- **D**, "South, because its office is older.", can be rejected without knowing anything about box plots, since the graph says nothing about age. D_why is also empty.
  **Repair:** D = "South, because its lower whisker is longer." D_why = "takes a whisker for the middle half". South's lower whisker is in fact longer than North's, so the option is tempting but still wrong.
