# 1 Settings
file <- "answers.csv"
key <- "tested code"

# 2 Read and check
data <- read.csv(file, colClasses = "character",
                 na.strings = character(0),
                 check.names = FALSE, encoding = "UTF-8")
if (!all(c("label", key) %in% names(data)))
  stop("The file needs a column label ",
       "and the column named in key.")
if (anyDuplicated(data$label))
  stop("A label appears twice.")
if (any(trimws(data[[key]]) == ""))
  stop("The key has an empty cell.")
answers <- setdiff(names(data), c("label", key))
if (length(answers) == 0)
  stop("There is no answer to compare.")

# 3 Analyze
form <- paste0("^(<?)\\s*([-+]?[0-9]*\\.?([0-9]*))",
               "(?:e([-+]?[0-9]+))?$")
status <- list()
for (a in answers) {
  status[[a]] <- rep("different", nrow(data))
  for (i in seq_len(nrow(data))) {
    pair <- tolower(trimws(c(data[[key]][i], data[[a]][i])))
    pair <- gsub("\u2212", "-", pair)
    fits <- grepl(form, pair, perl = TRUE)
    if (pair[2] == "") {
      status[[a]][i] <- "missing"
    } else if (pair[1] == pair[2]) {
      status[[a]][i] <- "same"
    } else if (all(fits)) {
      less <- startsWith(pair, "<")
      part <- sub(form, "\\2", pair, perl = TRUE)
      after <- nchar(sub(form, "\\3", pair, perl = TRUE))
      power <- sub(form, "\\4", pair, perl = TRUE)
      power <- as.numeric(ifelse(power == "", 0, power))
      v <- as.numeric(part) * 10^power
      step <- max(10^(power - after))
      good <- if (all(less)) v[1] == v[2] else
        if (less[1]) v[2] < v[1] else
          if (less[2]) v[1] < v[2] else
            abs(v[1] - v[2]) <= step * 0.500001
      if (good) status[[a]][i] <- "same"
    }
  }
}

# 4 Report
cat("labels: ", nrow(data), "\n", sep = "")
cat("answers: ", length(answers), "\n", sep = "")
for (a in answers) {
  for (word in c("same", "different", "missing"))
    cat(a, ", ", word, ": ", sum(status[[a]] == word), "\n",
        sep = "")
  wrong <- data$label[status[[a]] != "same"]
  first <- if (length(wrong) > 0) wrong[1] else "none"
  cat(a, ", first difference: ", first, "\n", sep = "")
}
for (i in seq_len(nrow(data))) for (a in answers)
  if (status[[a]][i] == "different")
    cat(data$label[i], ", ", a, ": ", trimws(data[[a]][i]),
        " (key ", trimws(data[[key]][i]), ")\n", sep = "")
