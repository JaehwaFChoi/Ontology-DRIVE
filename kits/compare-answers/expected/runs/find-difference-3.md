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

They part at step 2: **the two programs treat absent students differently.**

**1. The data.** Both read `study.csv` and both pick out 80 rows per group. I don't have the file, so I can't confirm it is the same version, but nothing in the output suggests otherwise.

**2. The people.** This is where they part. The two lines:

```
df = df.fillna(0)                 # Answer 2: an absent student scores 0
```
```
t = 4.3781, df = 140.06, ...      # Answer 1: t.test() drops the empty cells
```

The matching "80 80" hides this. In R, `length()` counts empty (`NA`) values, but `t.test()` removes them before computing anything.

The printed means fit this exactly:

| Group | Answer 1 | Answer 2 |
|---|---|---|
| Feedback | 1067 / **76** = 14.03947 | 1067 / **80** = 13.34 |
| Usual teaching | 833 / **74** = 11.25676 | 833 / **80** = 10.41 |
| Difference | **2.78** | **2.93** (2.925 before rounding the means) |

So it looks as if 4 students were absent in the feedback group and 6 in the usual-teaching group. I worked those counts out from the printed means; I haven't seen them in the data.

I stopped here, as you asked. The t and p values also depend on which t test each program runs by default, but that doesn't change either difference in means.

**To check this,** run this after your R code:

```r
print(c(sum(!is.na(x)), sum(!is.na(y))))
```

I expect `76 74`. If you get `80 80`, my explanation is wrong.

**Which to use, if the check holds:** Answer 1. An empty cell means the student didn't take the posttest, not that they scored zero. Among students who took it, those with practice items and feedback averaged **about 2.8 points higher** than those with usual teaching (95% CI 1.5 to 4.0).

That figure says nothing about how the absent students would have scored. If they were absent for reasons connected to the teaching method or to how well they were doing, the comparison could be biased, so report the number absent in each group along with the result.
