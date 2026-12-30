# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
reference <- "usual"
numbers <- "pretest"
same_rows_as <- ""

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"),
                 colClasses = setNames("character", group))
use <- trimws(strsplit(numbers, ",")[[1]])
more <- trimws(strsplit(same_rows_as, ",")[[1]])
if (!all(c(outcome, group, use, more) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
for (name in c(outcome, use)) {
  if (!is.numeric(data[[name]]))
    stop("This column holds text. Clean it first: ", name)
}
needed <- data[c(outcome, group, use, more)]
full <- data[complete.cases(needed), ]
found <- sort(unique(full[[group]]), method = "radix")
if (!reference %in% found)
  stop("The reference group is not in the data.")
names <- c(reference, found[found != reference])
n <- sapply(names, function(g) sum(full[[group]] == g))
if (length(names) < 2 || min(n) < 3)
  stop("At least two groups with three rows are needed.")

# 3 Analyze
y <- full[[outcome]]
x <- matrix(1, nrow(full), 1)
for (g in names[-1]) x <- cbind(x, full[[group]] == g)
for (name in use) x <- cbind(x, full[[name]])
against <- paste(names[-1], "against", reference)
colnames(x) <- c("intercept", against, use)
if (qr(x)$rank < ncol(x))
  stop("One predictor repeats the others.")
model <- lm(y ~ 0 + x)
tests <- summary(model)$coefficients
ends <- confint(model, level = 0.95)
no_groups <- lm(y ~ 0 + x[, c("intercept", use)])
groups_f <- anova(no_groups, model)
adjusted <- c()
for (i in seq_along(names)) {
  at <- colMeans(x)
  at[against] <- 0
  if (i > 1) at[i] <- 1
  adjusted[i] <- sum(at * coef(model))
}
cook <- cooks.distance(model)
df <- model$df.residual
left <- sum(resid(model)^2)
all <- sum((y - mean(y))^2)
png("residuals.png")
plot(fitted(model), resid(model),
     xlab = paste("predicted", outcome), ylab = "residual")
abline(h = 0)
invisible(dev.off())

# 4 Report
cat("outcome: ", outcome, "\n", sep = "")
for (i in 2:ncol(x))
  cat("predictor ", i - 1, ": ", colnames(x)[i], "\n",
      sep = "")
result <- c(
  "rows in the file" = nrow(data),
  "rows left out" = nrow(data) - nrow(full),
  "n" = nrow(full))
for (i in 1:ncol(x)) {
  one <- c(tests[i, 1:2], ends[i, ], tests[i, 3:4])
  labels <- c("b", "standard error", "95% lower",
              "95% upper", "t", "p")
  names(one) <- paste(labels, i - 1)
  result <- c(result, one)
}
result <- c(result,
  "df" = df,
  "R squared" = 1 - left / all,
  "adjusted R squared" = 1 - left / df / var(y),
  "typical residual" = sqrt(left / df),
  "F for the groups" = groups_f$F[2],
  "df for the groups" = groups_f$Df[2],
  "p for the groups" = groups_f$Pr[2])
line <- "%s: %.6g\n"
cat(sprintf(line, names(result), result), sep = "")
for (i in seq_along(names)) {
  cat(sprintf(line, paste("n of", names[i]), n[i]))
  cat(sprintf(line, paste("adjusted mean of", names[i]),
              adjusted[i]))
}
for (name in use) {
  others <- x[, colnames(x) != name]
  rest <- sum(resid(lm(x[, name] ~ others))^2)
  spread <- sum((x[, name] - mean(x[, name]))^2)
  cat(sprintf(line, paste("VIF of", name), spread / rest))
}
if (length(use) > 0) {
  own <- x
  for (g in against)
    for (name in use) own <- cbind(own, x[, g] * x[, name])
  slopes <- anova(model, lm(y ~ 0 + own))
  cat(sprintf(line, "F for different slopes", slopes$F[2]))
  cat(sprintf(line, "p for different slopes", slopes$Pr[2]))
}
cat(sprintf(line, "largest Cook's distance", max(cook)))
