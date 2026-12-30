# 1 Settings
file <- "study.csv"
first <- "practice_minutes"
second <- "posttest"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(first, second) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
for (name in c(first, second)) {
  if (!is.numeric(data[[name]]))
    stop("This column holds text. Clean it first: ", name)
}
both <- data[complete.cases(data[c(first, second)]), ]
x <- both[[first]]
y <- both[[second]]
if (nrow(both) < 4)
  stop("At least four complete rows are needed.")
if (length(unique(x)) == 1 || length(unique(y)) == 1)
  stop("All values in one column are the same.")

# 3 Analyze
png("scatter.png")
plot(x, y, xlab = first, ylab = second)
invisible(dev.off())
pearson <- cor.test(x, y, conf.level = 0.95)
rho <- cor(x, y, method = "spearman")

# 4 Report
cat("first: ", first, "\n", sep = "")
cat("second: ", second, "\n", sep = "")
result <- c(
  "rows in the file" = nrow(data),
  "rows left out" = nrow(data) - nrow(both),
  "n" = nrow(both),
  "first smallest" = min(x), "first largest" = max(x),
  "second smallest" = min(y), "second largest" = max(y),
  "r" = unname(pearson$estimate),
  "95% lower" = pearson$conf.int[1],
  "95% upper" = pearson$conf.int[2],
  "t" = unname(pearson$statistic),
  "df" = unname(pearson$parameter),
  "p" = pearson$p.value,
  "Spearman rho" = rho)
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
