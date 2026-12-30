# 1 Settings
file <- "study.csv"
rows <- "method"
order_rows <- "usual, practice, feedback"
columns <- "passed"
order_columns <- "yes, no"

# 2 Read and check
# character: a category written as 1, 2, 3 is a name here
data <- read.csv(file, na.strings = c("", "NA"),
                 colClasses = "character")
if (!all(c(rows, columns) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Count each person once.")
names_r <- trimws(strsplit(order_rows, ",")[[1]])
names_c <- trimws(strsplit(order_columns, ",")[[1]])
found_r <- sort(unique(data[[rows]]), method = "radix")
found_c <- sort(unique(data[[columns]]), method = "radix")
cat("rows in the file: ", toString(found_r), "\n", sep = "")
cat("columns in the file: ", toString(found_c), "\n",
    sep = "")
if (!identical(sort(names_r, method = "radix"), found_r) ||
    !identical(sort(names_c, method = "radix"), found_c))
  stop("The categories in the file differ from order.")
if (min(length(names_r), length(names_c)) < 2)
  stop("Each variable needs two categories.")
o <- table(factor(data[[rows]], levels = names_r),
           factor(data[[columns]], levels = names_c))
if (min(rowSums(o), colSums(o)) == 0)
  stop("A category has nobody in it.")

# 3 Analyze
n <- sum(o)
test <- suppressWarnings(chisq.test(o, correct = FALSE))
e <- test$expected
v <- sqrt(test$statistic / (n * (min(dim(o)) - 1)))
adjusted <- test$stdres

# 4 Report
cat(paste0("row ", seq_along(names_r), ": ", names_r, "\n"),
    sep = "")
cat(paste0("column ", seq_along(names_c), ": ", names_c,
           "\n"), sep = "")
result <- c("n" = n, "left out" = nrow(data) - n)
for (i in seq_along(names_r)) {
  for (j in seq_along(names_c)) {
    cell <- paste0("r", i, " c", j)
    result[paste("count", cell)] <- o[i, j]
    result[paste("percent of row", cell)] <-
      100 * o[i, j] / sum(o[i, ])
    result[paste("expected", cell)] <- e[i, j]
    result[paste("adjusted residual", cell)] <-
      adjusted[i, j]
  }
}
result["smallest expected count"] <- min(e)
result["expected counts under 5"] <- sum(e < 5)
result["chi-square"] <- test$statistic
result["df"] <- test$parameter
result["p"] <- test$p.value
result["Cramer's V"] <- v
if (all(dim(o) == 2)) {
  corrected <- suppressWarnings(chisq.test(o))
  result["corrected chi-square"] <- corrected$statistic
  result["corrected p"] <- corrected$p.value
  result["Fisher p"] <- fisher.test(o)$p.value
}
pairs <- length(names_r) * (length(names_r) - 1) / 2
for (i in 1:(length(names_r) - 1)) {
  for (j in (i + 1):length(names_r)) {
    two <- o[c(i, j), ]
    two <- two[, colSums(two) > 0, drop = FALSE]
    if (pairs > 1 && ncol(two) > 1) {
      part <- suppressWarnings(
        chisq.test(two, correct = FALSE))
      pair <- paste0("(rows ", i, " and ", j, ")")
      result[paste("chi-square", pair)] <- part$statistic
      result[paste("Bonferroni p", pair)] <-
        min(1, pairs * part$p.value)
    }
  }
}
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
