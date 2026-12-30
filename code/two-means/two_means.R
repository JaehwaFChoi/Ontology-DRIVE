# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
first <- "usual"
second <- "feedback"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
if (!is.numeric(data[[outcome]]))
  stop("The outcome column holds text. Clean it first.")
names <- sort(unique(data[[group]]))
if (!all(c(first, second) %in% names))
  stop("A group in the settings is not in the data.")
cat("groups in the file: ", toString(names), "\n", sep = "")
all_1 <- data[[outcome]][data[[group]] %in% first]
all_2 <- data[[outcome]][data[[group]] %in% second]
x1 <- all_1[!is.na(all_1)]
x2 <- all_2[!is.na(all_2)]
if (min(length(x1), length(x2)) < 2)
  stop("Each group needs at least two values.")
if (sd(x1) == 0 && sd(x2) == 0)
  stop("The values in each group are all the same.")

# 3 Analyze
welch <- t.test(x2, x1)
pooled <- t.test(x2, x1, var.equal = TRUE)
far <- c(abs(x1 - mean(x1)), abs(x2 - mean(x2)))
part <- factor(rep(1:2, c(length(x1), length(x2))))
levene <- anova(lm(far ~ part))
n1 <- length(x1)
n2 <- length(x2)
s <- sqrt(((n1 - 1) * var(x1) + (n2 - 1) * var(x2)) /
            (n1 + n2 - 2))
d <- (mean(x2) - mean(x1)) / s

# 4 Report
cat("group 1: ", first, "\n", sep = "")
cat("group 2: ", second, "\n", sep = "")
result <- c(
  "n 1" = n1, "n 2" = n2,
  "missing 1" = sum(is.na(all_1)),
  "missing 2" = sum(is.na(all_2)),
  "mean 1" = mean(x1), "mean 2" = mean(x2),
  "sd 1" = sd(x1), "sd 2" = sd(x2),
  "difference (2 - 1)" = mean(x2) - mean(x1),
  "95% lower" = welch$conf.int[1],
  "95% upper" = welch$conf.int[2],
  "Welch t" = unname(welch$statistic),
  "Welch df" = unname(welch$parameter),
  "Welch p" = welch$p.value,
  "pooled t" = unname(pooled$statistic),
  "pooled df" = unname(pooled$parameter),
  "pooled p" = pooled$p.value,
  "Levene F" = levene[1, "F value"],
  "Levene p" = levene[1, "Pr(>F)"],
  "Cohen's d" = d)
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
