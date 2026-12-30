# 1 Settings
report <- "report.txt"
outputs <- c("output.txt")
skip <- c("95")

# 2 Read and check
for (name in c(report, outputs)) if (!file.exists(name))
  stop("A file in the settings is not there: ", name)
labels <- c()
values <- c()
for (name in outputs) {
  text <- readLines(name, warn = FALSE,
                    encoding = "UTF-8")
  ends <- "^(.*): ([-+]?[0-9.]+(e[-+]?[0-9]+)?)\\s*$"
  text <- text[grepl(ends, text, perl = TRUE)]
  label <- trimws(sub(ends, "\\1", text, perl = TRUE))
  if (length(outputs) > 1 && length(label) > 0)
    label <- paste0(label, " [", name, "]")
  labels <- c(labels, label)
  value <- sub(ends, "\\2", text, perl = TRUE)
  values <- c(values, as.numeric(value))
}
if (length(values) == 0)
  stop("The output has no line that ends ",
       "with a label, a colon and a number.")
lines <- readLines(report, warn = FALSE, encoding = "UTF-8")
lines <- gsub("\u2212", "-", lines)

# 3 Analyze
number <- paste0(
  "(<\\s*)?(?<![\\w.])(-?)",
  "([0-9]{1,3}(?:,[0-9]{3})+(?:\\.[0-9]+)?",
  "|[0-9]*\\.[0-9]+|[0-9]+)(%?)")
shown <- c()
result <- c()
for (n in seq_along(lines)) {
  hits <- regmatches(
    lines[n], gregexpr(number, lines[n], perl = TRUE))[[1]]
  for (hit in hits) {
    less <- grepl("<", hit)
    minus <- grepl("-", hit)
    percent <- grepl("%", hit)
    digits <- gsub("[^0-9.,]", "", hit)
    if (digits %in% skip) next
    decimals <- nchar(sub("^[^.]*\\.?", "", digits))
    half <- 0.5 * 10^-decimals + 1e-9
    size <- as.numeric(gsub(",", "", digits))
    value <- if (minus) -size else size
    if (less) {
      p <- grepl("\\bp\\b", labels, perl = TRUE)
      same <- labels[p & values < size]
      turned <- c()
    } else {
      z <- list(values)
      if (percent) z <- list(values, 100 * values)
      near <- sapply(z, function(y) abs(y - value) <= half)
      away <- sapply(z, function(y) abs(y + value) <= half)
      near <- matrix(near, ncol = length(z))
      away <- matrix(away, ncol = length(z))
      same <- labels[rowSums(near) > 0]
      turned <- labels[rowSums(away) > 0]
    }
    all <- if (length(same) > 0) same else
      if (length(turned) > 0) c("OTHER SIGN", turned) else
        "NOT FOUND"
    result <- c(result, paste(all, collapse = "; "))
    shown <- c(shown, paste0(
      if (less) "< ", if (minus) "-", digits,
      if (percent) "%", " (line ", n, ")"))
  }
}
if (length(result) == 0)
  stop("The report has no number to check.")

# 4 Report
other <- sum(startsWith(result, "OTHER SIGN"))
missing <- sum(result == "NOT FOUND")
cat(sprintf("%d. %s: %s\n", seq_along(result), shown,
            result), sep = "")
cat("numbers checked: ", length(result), "\n", sep = "")
cat("found: ", length(result) - other - missing, "\n",
    sep = "")
cat("found with the other sign: ", other, "\n", sep = "")
cat("not found: ", missing, "\n", sep = "")
