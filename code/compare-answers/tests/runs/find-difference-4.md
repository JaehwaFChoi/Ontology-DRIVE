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

They part at step 2, **the treatment of missing values**. Answer 1 leaves absent students out, and Answer 2 counts each of them as a score of 0.

**The two lines**

Answer 2:

```python
df = df.fillna(0)
```

Answer 1:

```r
print(t.test(x, y))
```

The first turns every empty cell into 0. In the second, R's `t.test` drops empty values (`NA`) without saying so.

**Step 1, the data.** Both read a file called `study.csv` and take 80 rows per group. I don't have the file, so I can't confirm it is the same version, but nothing in the output suggests otherwise.

**Why the matching "80 80" is misleading.** R's `length()` counts empty values too, so `[1] 80 80` is the number of students assigned, not the number of scores tested. The printed means imply that fewer were tested:

| Group | Answer 1 mean | Implied total and count | Same total divided by 80 | Answer 2 mean |
|---|---|---|---|---|
| Feedback | 14.03947 | 1067 / 76 | 13.3375 | 13.34 |
| Usual | 11.25676 | 833 / 74 | 10.4125 | 10.41 |

So it looks as if 4 students were absent in the feedback group and 6 in the usual group. This accounts for both sets of means, and so for the gap between the differences: about 2.78 points in Answer 1 and 2.93 in Answer 2. I worked these counts out from the printed numbers; I haven't seen them in the data.

**One thing to run**, in the same R session as Answer 1:

```r
print(c(sum(!is.na(x)), sum(!is.na(y))))
```

If I'm right, it prints `76 74`. If it prints `80 80`, I'm wrong about the missing values, and the next thing to check is whether both programs read the same version of the file.
