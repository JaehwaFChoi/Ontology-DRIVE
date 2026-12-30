# Confidence in reading graphs, version 1

Written for the simulated graph-reading study. **No person has answered it.** The answers in `study.csv` are simulated, so they say nothing about whether these statements work.

**Definition.** How sure students are that they can get correct information from the graphs they meet in school and in the news: read a value, compare, and say what a graph shows.

**Who answers:** students in grades 9 to 11. **What the score is for:** to compare ways of teaching, not to judge a student.

**Instruction.** Think of the graphs you see in school and in the news. How much do you agree with each statement?

**Answers:** 1 strongly disagree · 2 disagree · 3 neither · 4 agree · 5 strongly agree

| Column | Statement | Part | Turned |
|---|---|---|---|
| `c1` | I can work out what one small step on a graph's scale is worth. | values and scales | |
| `c2` | I can see which of two lines is rising faster. | comparing and trends | |
| `c3` | I get mixed up when I read numbers from a graph's scale. | values and scales | yes |
| `c4` | I can say in my own words what a graph shows. | what a graph means | |
| `c5` | I can work out how much bigger one value on a graph is than another. | comparing and trends | |
| `c6` | I get lost when a graph shows several groups at once. | comparing and trends | yes |
| `c7` | I can tell whether a graph supports a claim that someone makes about it. | what a graph means | |
| `c8` | I need someone else to tell me what a graph means. | what a graph means | yes |

After the statements, one open question: *What makes graphs hard to read?*

**Score.** Turn `c3`, `c6` and `c8` (6 minus the answer). The score is the mean of the answers, for students with at least six.
