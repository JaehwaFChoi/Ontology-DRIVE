# 1 Settings
file <- "study.csv"
column <- "pretest"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!(column %in% names(data))) {
  stop("There is no column named ", column,
       ". The file has: ",
       paste(names(data), collapse = ", "),
       call. = FALSE)
}
values <- data[[column]]
numbers <- suppressWarnings(
  as.numeric(as.character(values)))
text <- values[!is.na(values) & is.na(numbers)]
if (length(text) > 0) {
  stop("The column ", column, " holds text, such as ",
       text[1], ". A mean needs numbers.",
       call. = FALSE)
}
if (all(is.na(numbers))) {
  stop("The column ", column, " is empty.",
       call. = FALSE)
}

# 3 Analyze
n <- sum(!is.na(numbers))
missing <- sum(is.na(numbers))
mean <- sum(numbers, na.rm = TRUE) / n

# 4 Report
cat("column: ", column, "\n", sep = "")
cat("rows: ", nrow(data), "\n", sep = "")
cat("missing: ", missing, "\n", sep = "")
cat("n: ", n, "\n", sep = "")
cat("smallest: ", signif(min(numbers, na.rm = TRUE), 6),
    "\n", sep = "")
cat("largest: ", signif(max(numbers, na.rm = TRUE), 6),
    "\n", sep = "")
cat("mean: ", signif(mean, 6), "\n", sep = "")
