# 1 Settings
file <- "study.csv"
outcome <- "c1"
group <- "method"
order <- "usual, practice, feedback"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
if (!is.numeric(data[[outcome]]))
  stop("The outcome column holds text. Clean it first.")
label <- trimws(strsplit(order, ",")[[1]])
found <- sort(unique(as.character(data[[group]])),
              method = "radix")
cat("groups in the file: ", toString(found), "\n", sep = "")
if (length(label) < 2 || !all(label %in% found))
  stop("A group in the settings is not in the data.")
part <- factor(data[[group]], levels = label)
missing <- table(part[is.na(data[[outcome]])])
used <- !is.na(part) & !is.na(data[[outcome]])
values <- data[[outcome]][used]
part <- part[used]
n <- table(part)
if (min(n) < 5)
  stop("Under 5 values in a group: use an exact test.")
if (length(unique(values)) == 1)
  stop("All values are the same.")

# 3 Analyze
ranks <- rank(values)
kruskal <- kruskal.test(values, part)

# 4 Report
result <- c()
for (i in seq_along(label)) {
  cat("group ", i, ": ", label[i], "\n", sep = "")
  mine <- part == label[i]
  result[paste("n", i)] <- n[i]
  result[paste("missing", i)] <- missing[i]
  result[paste("median", i)] <- median(values[mine])
  result[paste("mean rank", i)] <- mean(ranks[mine])
}
result["Kruskal-Wallis H"] <- kruskal$statistic
result["df"] <- kruskal$parameter
result["p"] <- kruskal$p.value
pairs <- length(label) * (length(label) - 1) / 2
for (i in 1:(length(label) - 1)) {
  for (j in (i + 1):length(label)) {
    test <- wilcox.test(values[part == label[j]],
                        values[part == label[i]],
                        exact = FALSE, correct = FALSE)
    u <- test$statistic
    pair <- paste0("(", j, " over ", i, ")")
    result[paste("chance of higher", pair)] <-
      u / n[[i]] / n[[j]]
    result[paste("Mann-Whitney U", pair)] <- u
    result[paste("Bonferroni p", pair)] <-
      min(1, pairs * test$p.value)
  }
}
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
