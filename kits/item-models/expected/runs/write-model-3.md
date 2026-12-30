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

Two things in your item affect the model:

- **B = 8 has two possible causes.** It is Friday's value, and it is also the number of light lines between the two bar tops (16 ÷ 2). I use the line-counting mistake as the main rule for B, and keep "reads Friday's bar" as a separate mistake.
- **With your three mistakes, the right answer is always the second smallest option.** Half the difference is below it, and the taller value and the sum are above it. Students could learn this across many items, so section 5 rotates the wrong options.

## 1. Stem

**Graph:** two bars, {day1} with value {a} and {day2} with value {b}.

**Text:** The graph shows the number of visitors at {place} on two days. How many more visitors were there on {day1} than on {day2}?

## 2. Parts

| Part | What may be put in | What must stay as it is |
|---|---|---|
| {place} | a zoo, a museum, a library, an aquarium, a park, a science center | A place where "visitors" makes sense |
| {day1} | Any day of the week | The day with the taller bar, named first in the question |
| {day2} | Any other day | The day with the shorter bar |
| {a} | Even number from 2 to 48, not a multiple of 10 | Larger than {b}; top sits on a light line between numbered lines |
| {b} | Even number from 2 to 48, not a multiple of 10 | Smaller than {a}; top sits on a light line between numbered lines |
| Graph | Bars drawn in week order, so the taller one may be left or right | Two bars; axis 0 to 50; a number every 10; a light line every 2; axis title "Number of visitors"; no values printed on the bars |
| Question | Nothing | "How many more ... than ..." |

## 3. Right answer

Let **d = a − b**. The right answer is **d**.

## 4. Wrong options

| Option | Mistake | Rule |
|---|---|---|
| B | Counts the light lines between the two bar tops as 1 visitor each, not 2 | d ÷ 2 |
| C | Adds the two values instead of finding the difference | a + b |
| D | Gives the taller bar's value and does not compare | a |
| E (alternative) | Gives the shorter bar's value and does not compare | b |
| F (alternative) | Finds the difference but slips by one light line | d − 2 |

F is a weaker mistake than the others, since it is a slip more than a misunderstanding. It is there so that the right answer can sometimes be the largest option.

## 5. Option sets and combinations to leave out

Each item uses one set. The right answer's position by size differs from set to set.

| Set | Wrong options | Right answer is | Extra condition | Number pairs available |
|---|---|---|---|---|
| 1 (yours) | B, C, D | 2nd smallest | none | 31 |
| 2 | E, C, D | smallest | a < 2b | 10 |
| 3 | B, E, C | 3rd smallest | a > 2b | 26 |
| 4 | B, E, F | largest | a > 2b, and a ≠ 2b + 2 | 25 |

Use the four sets equally often, and shuffle the order of the options. Set 2 has few number pairs, so vary the places and days to keep its items different.

**Leave out, in all sets:**

| Combination | Reason |
|---|---|
| a ≤ b | "How many more" would give zero or a negative number |
| a or b odd | The value falls between light lines and cannot be read with certainty |
| a or b above 48 | 50 is a numbered line, and anything higher is off the graph |
| a or b a multiple of 10 | It can be read straight from a number, which makes the item easier than yours |
| a + b above 50 | Where C is used, it would be larger than anything on the axis and easy to reject. I apply this to all sets so they draw on the same range |
| d below 8 | Very small answers and options (such as 1 or 2) look odd, and the bars look almost equal |
| a = 2b | d equals b, so reading only Friday's bar gives the right answer |
| day1 = day2 | There is nothing to compare |

**Leave out, in particular sets:**

| Sets | Combination | Reason |
|---|---|---|
| 1, 3, 4 | d not a multiple of 4 | d ÷ 2 would be odd, the only odd number among even ones |
| 1, 3, 4 | a = 3b | B and E give the same number. In sets 3 and 4 that duplicates an option; in set 1 you cannot tell which mistake was made |
| 4 | a = 2b + 2 | E and F give the same number |

**Your own item (24 and 8) has a = 3b, so this model will not produce it.** If you do not use students' wrong answers to diagnose mistakes, you can allow a = 3b in set 1.

With positive values and a > b, the right answer can never equal B, C, D or F. It equals E only when a = 2b, which is excluded.

## Worked example

**Values:** place = a museum, day1 = Saturday (a = 28), day2 = Wednesday (b = 12). The Wednesday bar is drawn on the left.

**Checks:** both values are even and not multiples of 10; a + b = 40, which is at most 50; d = 16, which is at least 8 and a multiple of 4; a is neither 2b (24) nor 3b (36).

Using set 1:

| Option | Rule | Value |
|---|---|---|
| Right answer | a − b = 28 − 12 | **16** |
| B | d ÷ 2 = 16 ÷ 2 | 8 |
| C | a + b = 28 + 12 | 40 |
| D | a | 28 |

The same values also fit set 3, since 28 is greater than 24. The options are then 16 (right), 8, 12 (E) and 40, and the right answer moves from second smallest to third smallest.

I checked by code that every allowed number pair in each set gives four different positive options, with the right answer in the position shown.
