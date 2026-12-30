# 1 Settings
file <- "study.csv"
first <- "pretest"
second <- "posttest"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(first, second) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. ",
       "Make one row for each person first.")
if (!is.numeric(data[[first]]) ||
    !is.numeric(data[[second]]))
  stop("A score column holds text. Clean it first.")
pairs <- data[complete.cases(data[c(first, second)]), ]
change <- pairs[[second]] - pairs[[first]]
moved <- change[change != 0]
if (length(moved) < 10)
  stop("Under 10 changes: use an exact test.")

# 3 Analyze
test <- wilcox.test(moved, exact = FALSE, correct = FALSE)
ranks <- rank(abs(moved))
up <- sum(ranks[moved > 0])
down <- sum(ranks[moved < 0])

# 4 Report
cat("first score: ", first, "\n", sep = "")
cat("second score: ", second, "\n", sep = "")
result <- c(
  "pairs" = nrow(pairs),
  "left out" = nrow(data) - nrow(pairs),
  "median 1" = median(pairs[[first]]),
  "median 2" = median(pairs[[second]]),
  "median change (2 - 1)" = median(change),
  "went up" = sum(change > 0),
  "stayed the same" = sum(change == 0),
  "went down" = sum(change < 0),
  "rank sum up" = up, "rank sum down" = down,
  "Wilcoxon p" = test$p.value)
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
