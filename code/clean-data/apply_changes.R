# 1 Settings
file <- "study_raw.csv"
changes_file <- "changes.csv"
id_column <- "id"
group <- "method"
save_as <- "study_clean.csv"

# 2 Read and check
data <- read.csv(file, colClasses = "character",
                 na.strings = character(0))
changes <- read.csv(changes_file,
                    colClasses = "character",
                    na.strings = character(0))
needed <- c("line", "id", "column", "old", "new",
            "reason")
if (!all(needed %in% names(changes)))
  stop("The list of changes lacks a column.")
if (!all(c(id_column, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
if (save_as == file)
  stop("Never write over the original file.")
if (any(trimws(changes$reason) == ""))
  stop("A change has no reason.")

# 3 Analyze
clean <- data
remove <- c()
changed <- emptied <- kept <- 0
for (k in seq_len(nrow(changes))) {
  c1 <- changes[k, ]
  i <- as.integer(c1$line) - 1
  where <- paste("line", c1$line)
  if (!i %in% seq_len(nrow(data)) ||
      data[i, id_column] != c1$id)
    stop("Another id stands in ", where)
  if (c1$column == "(row)") {
    if (c1$new != "remove")
      stop("Write remove in ", where)
    remove <- c(remove, i)
    next
  }
  if (!c1$column %in% names(data))
    stop("No such column: ", c1$column)
  now <- clean[i, c1$column]
  if (trimws(now) != trimws(c1$old))
    stop("Another old value in ", where)
  clean[i, c1$column] <- c1$new
  kept <- kept + (c1$new == now)
  changed <- changed + (c1$new != now)
  emptied <- emptied + (c1$new == "" && now != "")
}
if (length(remove) > 0) clean <- clean[-remove, ]
if (anyDuplicated(clean[[id_column]]))
  stop("An id still appears twice.")
write.csv(clean, save_as, row.names = FALSE)

# 4 Report
people <- table(clean[[group]])
people <- people[order(names(people), method = "radix")]
result <- c(
  "rows before" = nrow(data),
  "rows removed" = length(remove),
  "rows after" = nrow(clean),
  "people before" = length(unique(data[[id_column]])),
  "people after" = length(unique(clean[[id_column]])),
  "cells changed" = changed,
  "of these, made empty" = emptied,
  "values looked at and kept" = kept,
  "empty cells after" = sum(clean == ""),
  "groups" = toString(names(people)),
  "people in each group" = toString(people))
cat(paste0(names(result), ": ", result, "\n"), sep = "")
