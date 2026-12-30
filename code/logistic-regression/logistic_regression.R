# 1 Settings
file <- "study.csv"
outcome <- "passed"
event <- "yes"
group <- "method"
reference <- "usual"
numbers <- "pretest"
predict_at <- "12"

# 2 Read and check
as_text <- setNames(c("character", "character"),
                    c(group, outcome))
data <- read.csv(file, na.strings = c("", "NA"),
                 colClasses = as_text)
use <- trimws(strsplit(numbers, ",")[[1]])
at <- as.numeric(strsplit(predict_at, ",")[[1]])
if (!all(c(outcome, group, use) %in% names(data)))
  stop("A column in the settings is not in the file.")
if (length(at) != length(use))
  stop("Give predict_at one value for each ",
       "column in numbers.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
for (name in use) {
  if (!is.numeric(data[[name]]))
    stop("This column holds text. Clean it first: ", name)
}
full <- data[complete.cases(data[c(outcome, group, use)]), ]
if (length(unique(full[[outcome]])) != 2)
  stop("The outcome must have two values.")
if (!event %in% full[[outcome]])
  stop("The event is not in the outcome column.")
found <- sort(unique(full[[group]]), method = "radix")
if (!reference %in% found)
  stop("The reference group is not in the data.")
names <- c(reference, found[found != reference])
y <- (full[[outcome]] == event) * 1
share <- tapply(y, full[[group]], mean)[names]
if (min(share) == 0 || max(share) == 1)
  stop("In one group everybody has the same ",
       "outcome.")

# 3 Analyze
x <- matrix(1, nrow(full), 1)
for (g in names[-1]) x <- cbind(x, full[[group]] == g)
for (name in use) x <- cbind(x, full[[name]])
against <- if (length(names) > 1)
  paste(names[-1], "against", reference)
colnames(x) <- c("intercept", against, use)
if (qr(x)$rank < ncol(x))
  stop("One predictor repeats the others.")
model <- suppressWarnings(glm(y ~ 0 + x, family = binomial,
                              epsilon = 1e-12, maxit = 100))
if (deviance(model) < 0.001)
  stop("The predictors tell the two outcomes ",
       "apart without error.")
if (!model$converged) stop("The model did not converge.")
if (any(fitted(model) < 1e-8 | fitted(model) > 1 - 1e-8))
  stop("For some people the probability is 0 or 1. ",
       "Look for a value that decides the outcome.")
tests <- summary(model)$coefficients
ends <- confint.default(model, level = 0.95)
null <- deviance(glm(y ~ 1, family = binomial))
chi2 <- null - deviance(model)
k <- ncol(x) - 1
rarer <- min(sum(y), sum(1 - y))
chances <- c()
for (i in seq_along(names)) {
  row <- c(1, names[-1] == names[i], at)
  log_odds <- sum(row * coef(model))
  chances[i] <- 1 / (1 + exp(-log_odds))
}

# 4 Report
cat("outcome: ", outcome, "\n", sep = "")
cat("event: ", event, "\n", sep = "")
for (i in seq_len(k))
  cat("predictor ", i, ": ", colnames(x)[i + 1], "\n",
      sep = "")
result <- c(
  "rows in the file" = nrow(data),
  "rows left out" = nrow(data) - nrow(full),
  "n" = nrow(full),
  "n with the event" = sum(y),
  "rarer outcome for each predictor" = rarer / k)
for (i in 1:ncol(x)) {
  one <- tests[i, ]
  names(one) <- paste(c("b", "standard error", "z", "p"),
                      i - 1)
  result <- c(result, one)
  if (i > 1) {
    odds <- exp(c(tests[i, 1], ends[i, ]))
    names(odds) <- paste(c("odds ratio", "95% lower",
                           "95% upper"), i - 1)
    result <- c(result, odds)
  }
}
result <- c(result,
  "chi-square of the model" = chi2,
  "df of the model" = k,
  "p of the model" = pchisq(chi2, k, lower.tail = FALSE),
  "McFadden R squared" = chi2 / null)
line <- "%s: %.6g\n"
cat(sprintf(line, names(result), result), sep = "")
for (i in seq_along(use))
  cat(sprintf(line, paste("predict at,", use[i]), at[i]))
for (i in seq_along(names)) {
  cat(sprintf(line, paste("observed share of", names[i]),
              share[i]))
  cat(sprintf(line,
              paste("predicted probability of", names[i]),
              chances[i]))
}
