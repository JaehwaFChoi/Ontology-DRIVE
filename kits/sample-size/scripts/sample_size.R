# 1 Settings
difference <- 2
sd <- 4
alpha <- 0.05
power <- 0.80
loss <- 0.20

# 2 Read and check
if (difference == 0) {
  stop("difference is 0. Name the smallest ",
       "difference that would matter.", call. = FALSE)
}
if (sd <= 0) stop("sd must be above 0.", call. = FALSE)
if (alpha <= 0 || power <= alpha || power >= 1) {
  stop("alpha and power must lie between ",
       "0 and 1, and power above alpha.", call. = FALSE)
}
if (loss < 0 || loss >= 1) {
  stop("loss is a share: 0.20 means that ",
       "one in five has no score.", call. = FALSE)
}

# 3 Analyze
d <- abs(difference) / sd
z <- qnorm(1 - alpha / 2)
quick <- 2 * ((z + qnorm(power)) / d)^2 + z^2 / 4
quick <- ceiling(round(quick, 6))
n <- max(quick - 5, 2)
while (power.t.test(n, d, 1, alpha,
                    strict = TRUE)$power < power) {
  n <- n + 1
}
chance <- power.t.test(n, d, 1, alpha,
                      strict = TRUE)$power
invite <- ceiling(round(n / (1 - loss), 6))
half <- qt(1 - alpha / 2, 2 * n - 2) * sd * sqrt(2 / n)

# 4 Report
cat("difference in standard deviations: ",
    signif(d, 6), "\n", sep = "")
cat("n per group, quick formula: ", quick, "\n", sep = "")
cat("n per group: ", n, "\n", sep = "")
cat("n in all: ", 2 * n, "\n", sep = "")
cat("chance of a significant result: ",
    signif(chance, 6), "\n", sep = "")
cat("half-width of the interval: ",
    signif(half, 6), "\n", sep = "")
cat("to invite per group: ", invite, "\n", sep = "")
cat("to invite in all: ", 2 * invite, "\n", sep = "")
