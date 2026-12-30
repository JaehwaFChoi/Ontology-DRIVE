---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Here is a multiple-choice item that works:

  The item is about a bar graph with two bars. Tuesday is 24, Friday is 8. The vertical axis shows the number of visitors from 0 to 50, with a number every 10 and a light line every 2.

  The graph shows the number of visitors at a zoo on two days. How many more visitors were there on Tuesday than on Friday?

  A) 16 (right)
  B) 8
  C) 32
  D) 24

  I want to make many items like it with code. Do not write any items. Write the item model:

  1. The stem, with a name in curly brackets for each part that changes.
  2. A table of these parts: what may be put in, and what must stay as it is.
  3. A rule that gives the right answer from the changing parts.
  4. For each wrong option, the mistake a person makes, and a rule that gives the option from the same parts.
  5. The combinations that must be left out, each with the reason. Think of options that become equal, values that can't be read from the material, and answers that look odd beside the others.

  Then work through one example by hand: choose values, and show the right answer and each wrong option from your rules.
files: none
---

# Item model: difference between two bars

## 1. Stem

> The graph shows the number of {people} at {place} on two days. How many more {people} were there on {day_more} than on {day_less}?

**Graph:** two bars, {day_more} with height {a} and {day_less} with height {b}. The vertical axis is titled "Number of {people}".

## 2. Parts

| Part | What may be put in | What must stay as it is |
|---|---|---|
| {people}, {place} | Chosen together as a pair: visitors / a zoo; visitors / a museum; children / a swimming pool; cars / a parking lot | A plural noun for things that can be counted and can "be at" the place. The same noun is used in both sentences and in the axis title. |
| {day_more} | Any day of the week | It is the day with the taller bar. |
| {day_less} | Any other day of the week | It is the day with the shorter bar. |
| {a} | An even number from 4 to 48, not a multiple of 10 | a > b |
| {b} | An even number from 2 to 46, not a multiple of 10 | b < a |
| Bar order | Calendar order, Monday first | So the taller bar can be on the left or the right. |
| Axis | Nothing changes | 0 to 50, a number every 10, a light line every 2 |
| Question | Nothing changes | "How many more ... than ..." |

The limits on {a} and {b} also depend on each other; see part 5.

## 3. Right answer

**Key = a − b**

## 4. Wrong options

| Option | Mistake | Rule |
|---|---|---|
| B | Gives the number for one day, the shorter bar, without comparing | b |
| C | Adds the two numbers, reading "how many more" as "how many in all" | a + b |
| D | Gives the number for the day named first, the taller bar, without comparing | a |

**Check option B in your example.** There, 8 is Friday's value, but it is also what a student gets by counting the light lines between the bars as 1 each: there are 8 of them. I used "Friday's value" above. If you meant the scale mistake, the rule for B is **(a − b) / 2**. It tests graph reading more directly, but then add the exclusion a − b ≠ 2b, so that it never equals Friday's value. That exclusion removes your example (16 = 2 × 8).

## 5. Combinations to leave out

| Leave out | Reason |
|---|---|
| a = b | The key is 0, B equals D, and there is no "more". |
| a < b | The key is negative and the question is false. |
| a = 2b | a − b equals b, so the key and B are the same number. |
| b = 0 | There is no bar to see, the key equals D, and C equals D. |
| Odd a or b | The top of the bar falls between light lines and has to be estimated. |
| a or b above 50 | The value is off the axis. |
| a or b a multiple of 10 | It can be read straight from a numbered line, so the item becomes easier than the others. |
| a + b above 50 | C is larger than anything the axis shows and may be rejected on sight. |
| a − b below 6 | The key is 2 or 4, much smaller than the other values, and the bars look almost equal. |
| day_more = day_less | The question makes no sense. |

The last three rows about numbers (multiples of 10, a + b above 50, small differences) are design choices you can relax. The others prevent broken items.

These rules leave **80 pairs (a, b)**, and every one gives four different options.

**A clue to watch for.** D is always the second-largest option and C the largest, so the key is always one of the two smallest. It is the second smallest when a > 2b (65 pairs) and the smallest when a < 2b (15 pairs). If you draw pairs at random, "pick the second smallest" will work about 81% of the time. To prevent that, first choose one of the two groups with equal chance, then choose a pair within it. Also shuffle the positions of the options so the key is not always A.

**Optional.** When a = 3b (as with 24 and 8), option B also matches the miscounted-lines mistake described in part 4. Leaving out a = 3b would make that wrong answer easier to interpret, but it would also remove your example, so I have not made it a rule.

## Worked example

**Values:** visitors / a museum; day_more = Thursday, a = 32; day_less = Monday, b = 14.

**Exclusion check:** both are even and neither is a multiple of 10; 32 > 14; 32 is not 2 × 14; the sum is 46, not above 50; the difference is 18, at least 6.

**Graph:** Monday (14, two light lines above 10) on the left, Thursday (32, one light line above 30) on the right.

**Stem:** The graph shows the number of visitors at a museum on two days. How many more visitors were there on Thursday than on Monday?

| Option | Rule | Value |
|---|---|---|
| Right answer | a − b = 32 − 14 | **18** |
| Shorter bar only | b | 14 |
| Added | a + b = 32 + 14 | 46 |
| Taller bar only | a | 32 |

With the other rule for B, (a − b) / 2, that option would be 9.
