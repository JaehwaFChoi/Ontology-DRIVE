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

## 1. Stem

> The graph shows the number of visitors at {place} on two days. How many more visitors were there on {day_more} than on {day_less}?

The graph is generated from the same parts: two bars labelled {day_more} and {day_less}, with heights {a} and {b}.

## 2. Parts

| Part | What may be put in | What must stay as it is |
|---|---|---|
| {place} | a zoo, a museum, a library, a pool | A place where "visitors" makes sense. The same place applies to both bars. |
| {day_more} | Any day of the week | Always names the taller bar, so the answer is never negative. |
| {day_less} | Any other day | Differs from {day_more}. |
| {a} | Even whole number, height of the {day_more} bar | a > b |
| {b} | Even whole number, height of the {day_less} bar | b > 0 |
| Bar order | Set by the days: draw them Monday to Sunday | Don't always put the taller bar first. Let {day_more} be the earlier day in about half the items. |
| Axis | Nothing changes | 0 to 50, a number every 10, a light line every 2. |
| Wording | Nothing changes | "visitors", "two days", "How many more ... than on ...". |

## 3. Right answer

**key = a − b**

## 4. Wrong options

| Option | Mistake | Rule |
|---|---|---|
| B | Reads the {day_less} bar and gives it as the answer, without comparing | b |
| C | Adds the two bars instead of subtracting ("more" is taken to mean "add") | a + b |
| D | Reads the {day_more} bar and stops, answering "how many on {day_more}?" | a |

## 5. Combinations to leave out

**Required**

| Leave out | Reason |
|---|---|
| a = 2b | a − b equals b, so option B is also the right answer. |
| a = b | The key is 0, D equals B, and there is no "more". |
| b = 0 | The bar is invisible, D and C both equal the key, and B is 0. |
| a or b odd | The bar ends between two light lines, so the value has to be guessed. |
| a or b above 50 | The bar runs off the graph. |
| a + b above 50 | C is larger than anything the axis shows, so it can be rejected without working it out. |

**Recommended, so that nothing looks odd or gets too easy**

| Leave out | Reason |
|---|---|
| b < 6 | A very short bar is hard to read, and B looks tiny beside the other options. |
| a − b < 6 | The bars look almost the same, and the key looks tiny beside a, b and a + b. |
| a or b a multiple of 10 | The value sits on a numbered line, so the light lines are never tested. |

**Optional:** also leave out pairs where a − b or a + b is a multiple of 10, because a single round number can stand out among the options.

With b < a, the required rules allow **136** number pairs. Adding the recommended rules leaves **48**, and adding the optional one leaves **20**. I would skip the optional rule unless you see students picking or avoiding round numbers. Changing the days and places gives more versions, but they test the same arithmetic.

**Option order.** C is always the largest number and the key never is. Shuffle the options, and balance which letter is correct.

**One thing to check in your item.** Option B, 8, has a second explanation. From 8 to 24 is 8 light lines, so a student who counts each line as 1 also gets 8. This happens whenever a = 3b. If you want each wrong option to point to only one mistake, leave out a = 3b too (48 pairs becomes 45, or 20 becomes 17). That would also exclude your 24 and 8. If line counting is the mistake you care more about, change the rule for B to (a − b) / 2. It gives the same 8 for your item, and different values from b whenever a is not 3b.

## Worked example

Values: {place} = a museum, {day_more} = Thursday, {day_less} = Monday, a = 34, b = 12. Monday is drawn first, so the taller bar is on the right.

| Option | Rule | Value |
|---|---|---|
| Right answer | a − b = 34 − 12 | **22** |
| Reads only the shorter bar | b | 12 |
| Adds | a + b = 34 + 12 | 46 |
| Reads only the taller bar | a | 34 |

Checks:
- The four values 22, 12, 46 and 34 are all different.
- 34 and 12 are even, so both can be read from the light lines, and neither is on a numbered line.
- 46 fits on the axis.
- b and a − b are both at least 6.
- a is not 2b (24) or 3b (36).
- Neither 22 nor 46 is a multiple of 10, so the pair also passes the optional rule.
