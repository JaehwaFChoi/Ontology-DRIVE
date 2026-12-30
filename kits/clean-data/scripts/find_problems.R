# 1 Settings
file <- "study_raw.csv"
rules_file <- "rules.csv"
id_column <- "id"
save_as <- "problems.csv"

# 2 Read and check
data <- read.csv(file, colClasses = "character",
                 na.strings = character(0))
rules <- read.csv(rules_file, colClasses = "character",
                  na.strings = character(0))
if (!id_column %in% names(data))
  stop("The id column is not in the file.")
if (!setequal(rules$column, names(data)))
  stop("The rules and the file have different columns.")
if (any(trimws(data[[id_column]]) == ""))
  stop("A row has no id.")

# 3 Analyze
again <- duplicated(data[[id_column]])
copy <- duplicated(data)
found <- list()
for (i in seq_len(nrow(data))) {
  problems <- list()
  if (again[i]) {
    same <- if (copy[i]) "a copy" else "the same id"
    problems <- list(c("(row)", same, "id seen before"))
  }
  for (j in seq_len(nrow(rules))) {
    r <- rules[j, ]
    value <- data[i, r$column]
    if (value == "" || r$kind == "id") next
    problem <- ""
    if (r$kind == "name") {
      allowed <- strsplit(r$allowed, "|", fixed = TRUE)
      if (!value %in% allowed[[1]])
        problem <- "name not in the rules"
    } else {
      number <- suppressWarnings(as.numeric(value))
      if (is.na(number)) {
        problem <- "text in a number column"
      } else if (r$low != "" &&
                 number < as.numeric(r$low)) {
        problem <- "below the lowest value"
      } else if (r$high != "" &&
                 number > as.numeric(r$high)) {
        problem <- "above the highest value"
      }
    }
    if (problem != "")
      problems <- c(problems,
                    list(c(r$column, value, problem)))
  }
  for (p in problems)
    found <- c(found, list(c(
      i + 1, data[i, id_column], p, "", "")))
}
problems <- as.data.frame(
  matrix(as.character(unlist(found)), ncol = 7,
         byrow = TRUE))
names(problems) <- c("line", "id", "column", "old",
                     "problem", "new", "reason")
write.csv(problems, save_as, row.names = FALSE)

# 4 Report
result <- c(
  "rows" = nrow(data),
  "different ids" = length(unique(data[[id_column]])),
  "rows with an id seen before" = sum(again),
  "rows that are full copies" = sum(copy))
kinds <- c("name not in the rules",
           "text in a number column",
           "below the lowest value",
           "above the highest value")
result[kinds] <- colSums(outer(problems$problem, kinds,
                               "=="))
result["empty cells"] <- sum(data == "")
result["lines in the list of problems"] <- nrow(problems)
cat(paste0(names(result), ": ", result, "\n"), sep = "")
