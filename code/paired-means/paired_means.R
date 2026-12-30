# 1 Settings
file <- "study.csv"
first <- "pretest"
second <- "posttest"
group <- "method"    # keep the people of one group only;
keep <- "feedback"   # everybody: group <- "", keep <- ""

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
needed <- c(first, second, group[group != ""])
if (!all(needed %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. ",
       "Make one row for each person first.")
if (!is.numeric(data[[first]]) ||
    !is.numeric(data[[second]]))
  stop("A score column holds text. Clean it first.")
if (group != "") {
  if (!keep %in% data[[group]])
    stop("The group in the settings is not in the data.")
  data <- data[data[[group]] %in% keep, ]
}
pairs <- data[complete.cases(data[c(first, second)]), ]
if (nrow(pairs) < 2)
  stop("At least two complete pairs needed.")
x1 <- pairs[[first]]
x2 <- pairs[[second]]
change <- x2 - x1
if (length(unique(change)) == 1)
  stop("Every pair has the same difference.")

# 3 Analyze
test <- t.test(x2, x1, paired = TRUE)
d_z <- mean(change) / sd(change)
d_av <- mean(change) / sqrt((var(x1) + var(x2)) / 2)

# 4 Report
cat("first score: ", first, "\n", sep = "")
cat("second score: ", second, "\n", sep = "")
cat("people: ", if (group == "") "all" else keep, "\n",
    sep = "")
result <- c(
  "pairs" = nrow(pairs),
  "left out" = nrow(data) - nrow(pairs),
  "mean 1" = mean(x1), "mean 2" = mean(x2),
  "sd 1" = sd(x1), "sd 2" = sd(x2),
  "correlation" = cor(x1, x2),
  "mean change (2 - 1)" = mean(change),
  "sd of the changes" = sd(change),
  "95% lower" = test$conf.int[1],
  "95% upper" = test$conf.int[2],
  "paired t" = unname(test$statistic),
  "df" = unname(test$parameter), "p" = test$p.value,
  "d (sd of the changes)" = d_z,
  "d (sd of the scores)" = d_av,
  "went up" = sum(change > 0),
  "stayed the same" = sum(change == 0),
  "went down" = sum(change < 0))
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
