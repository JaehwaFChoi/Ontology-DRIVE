---
date: '2026-12-30'
model: claude-sonnet-5-6
where: Claude Code, a fresh agent that saw only the request and the files named here and could run Python
request: |
  Two answers to the same question do not agree.

  The question: How much higher is the mean posttest of students with practice items and feedback than that of students with usual teaching?

  The data: study.csv, 240 rows, one for each student. Two of the three groups are compared, 80 students assigned to each. An empty cell means that the student was absent.

  Answer 1: I ran this in R:

  d <- read.csv("study.csv")
  x <- d$posttest[d$method == "feedback"]
  y <- d$posttest[d$method == "usual"]
  print(c(length(x), length(y)))
  print(t.test(x, y))

  It printed:

  [1] 80 80

  	Welch Two Sample t-test

  data:  x and y
  t = 4.3781, df = 140.06, p-value = 2.326e-05
  alternative hypothesis: true difference in means is not equal to 0
  95 percent confidence interval:
   1.526111 4.039322
  sample estimates:
  mean of x mean of y 
   14.03947  11.25676

  Answer 2: An AI wrote and ran this in Python:

  import pandas as pd
  from scipy import stats
  df = pd.read_csv("study.csv")
  df = df.fillna(0)
  a = df[df["method"] == "usual"]["posttest"]
  b = df[df["method"] == "feedback"]["posttest"]
  print("n:", len(a), len(b))
  print("means:", round(a.mean(), 2), round(b.mean(), 2))
  print(stats.ttest_ind(b, a))

  It printed:

  n: 80 80
  means: 10.41 13.34
  TtestResult(statistic=np.float64(3.8325274914500036), pvalue=np.float64(0.00018270867130251698), df=np.float64(158.0))

  Find out where they part. Go in this order and stop at the first place that explains the difference:

  1. the data: the same file, the same version, the same rows?
  2. the people: the same number in each group, and the same treatment of missing values?
  3. the method: the same test or model, the same groups, the same direction?
  4. the defaults: settings that a program chooses when nobody says anything;
  5. rounding.

  For the place you stop at, quote the two lines that show it. Then name one thing that I can run or look up to find out whether you are right. If the answers don't show enough to decide, say what is missing. Do not say which answer is right before that.
files: none; everything is in the request
---

**The answers part at step 2: they treat absent students differently.**

**1. The data.** Both use a file called `study.csv` and take the same two groups. I don't have the file, so I can't confirm it is the same version, but the printed numbers are consistent with one dataset (see below).

**2. The people.** These two lines show the difference:

Answer 2's code:
```
df = df.fillna(0)
```
Answer 1's code:
```
print(t.test(x, y))
```

Answer 2 turns every empty cell into a score of 0 and keeps all 80 students per group. In Answer 1, R reads an empty score as `NA`, and `t.test` drops it without saying so. The `[1] 80 80` above the test does not show that 80 scores were used, because `length` counts the `NA`s too.

The printed means imply these counts, which I worked out from the output rather than from your file:

| Group | Took the posttest | Absent | Total of scores | Answer 1: total ÷ present | Answer 2: total ÷ 80 |
|---|---|---|---|---|---|
| Feedback | 76 | 4 | 1067 | 14.04 | 13.34 |
| Usual teaching | 74 | 6 | 833 | 11.26 | 10.41 |

So the difference is **2.78 points** in Answer 1 and **2.93 points** in Answer 2 (2.925 before rounding). The same totals fit both answers, and they also reproduce Answer 1's degrees of freedom to within rounding.

I stopped here. The two programs also use different t-tests by default (R uses Welch, `ttest_ind` assumes equal variances), but that does not change either mean.

**Check it yourself.** Run this in R:

```r
d <- read.csv("study.csv")
table(d$method, is.na(d$posttest))
```

If I'm right, the `TRUE` column (absent) shows 4 for `feedback` and 6 for `usual`. If it shows something else, my explanation is wrong or the file is not the one behind these outputs.

**Which to use.** For your question as worded, I would use Answer 1's approach: an absent student has no posttest score, and counting it as 0 mixes attendance with achievement. The exception is if your study or course rules say in advance that absence scores 0.

Report it as "2.8 points higher among students who took the posttest (95% CI 1.5 to 4.0; 76 and 74 students)". Dropping absent students has its own assumption: if weaker students were more likely to miss the test in one group, the comparison is biased. So report the absences too, and check why those students were away if you can.
