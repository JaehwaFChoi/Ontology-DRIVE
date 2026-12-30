# 1 Settings
file <- "study.csv"
outcome <- "posttest"
predictor <- "practice_minutes"
predict_at <- 90

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, predictor) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
for (name in c(outcome, predictor)) {
  if (!is.numeric(data[[name]]))
    stop("This column holds text. Clean it first: ", name)
}
both <- data[complete.cases(data[c(outcome, predictor)]), ]
x <- both[[predictor]]
y <- both[[outcome]]
if (nrow(both) < 4)
  stop("At least four complete rows are needed.")
if (length(unique(x)) == 1 || length(unique(y)) == 1)
  stop("All values in one column are the same.")
if (predict_at < min(x) || predict_at > max(x))
  stop("predict_at is outside the data.")

# 3 Analyze
line <- lm(y ~ x)
test <- summary(line)$coefficients["x", ]
ends <- confint(line, "x", level = 0.95)
new <- data.frame(x = predict_at)
average <- predict(line, new, interval = "confidence")
person <- predict(line, new, interval = "prediction")
cook <- cooks.distance(line)
i <- which.max(cook)
without <- summary(lm(y[-i] ~ x[-i]))$coefficients
png("residuals.png")
plot(fitted(line), resid(line),
     xlab = paste("predicted", outcome), ylab = "residual")
abline(h = 0)
invisible(dev.off())

# 4 Report
cat("outcome: ", outcome, "\n", sep = "")
cat("predictor: ", predictor, "\n", sep = "")
result <- c(
  "rows in the file" = nrow(data),
  "rows left out" = nrow(data) - nrow(both),
  "n" = nrow(both),
  "predictor smallest" = min(x),
  "predictor largest" = max(x),
  "outcome smallest" = min(y),
  "outcome largest" = max(y),
  "intercept" = coef(line)[[1]],
  "slope" = coef(line)[[2]],
  "standard error of the slope" = test[[2]],
  "95% lower" = ends[1],
  "95% upper" = ends[2],
  "t" = test[[3]],
  "df" = line$df.residual,
  "p" = test[[4]],
  "r squared" = summary(line)$r.squared,
  "typical residual" = summary(line)$sigma,
  "predict at" = predict_at,
  "prediction" = average[1],
  "mean of such people, lower" = average[2],
  "mean of such people, upper" = average[3],
  "one such person, lower" = person[2],
  "one such person, upper" = person[3],
  "strongest pull, predictor value" = x[i],
  "strongest pull, outcome value" = y[i],
  "its Cook's distance" = cook[[i]],
  "slope without it" = without[2, 1],
  "p without it" = without[2, 4])
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
