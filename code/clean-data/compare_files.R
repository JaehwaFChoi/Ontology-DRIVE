# 1 Settings
before <- "study_raw.csv"
after <- "study_clean.csv"
changes_file <- "changes.csv"
id_column <- "id"
save_as <- "differences.csv"

# 2 Read and check
old <- read.csv(before, colClasses = "character",
                na.strings = character(0))
new <- read.csv(after, colClasses = "character",
                na.strings = character(0))
logged <- c()
if (changes_file != "") {
  log <- read.csv(changes_file, colClasses = "character",
                  na.strings = character(0))
  logged <- paste(log$id, log$column, log$new, sep = "|")
}
for (data in list(old, new)) {
  if (!id_column %in% names(data))
    stop("The id column is not in a file.")
  if (length(unique(data[[id_column]])) < 2)
    stop("The id column holds no ids.")
}

# 3 Analyze
old_ids <- unique(old[[id_column]])
new_ids <- unique(new[[id_column]])
lost <- setdiff(old_ids, new_ids)
added <- setdiff(new_ids, old_ids)
both <- intersect(old_ids, new_ids)
columns <- setdiff(intersect(names(old), names(new)),
                   id_column)
one <- old[!duplicated(old[[id_column]]), ]
two <- new[!duplicated(new[[id_column]]), ]
found <- list()
for (x in lost)
  found <- c(found,
             list(c(x, "(row)", "in the file", "gone")))
for (x in both) for (c1 in columns) {
  a <- one[one[[id_column]] == x, c1]
  b <- two[two[[id_column]] == x, c1]
  if (a == b) next
  numbers <- suppressWarnings(as.numeric(c(a, b)))
  if (isTRUE(numbers[1] == numbers[2])) next
  found <- c(found, list(c(x, c1, a, b)))
}
result <- as.data.frame(
  matrix(as.character(unlist(found)), ncol = 4,
         byrow = TRUE))
names(result) <- c("id", "column", "before", "after")
known <- paste(result$id, result$column, result$after,
               sep = "|") %in% logged
result$in_log <- ifelse(known, "yes", "no")
write.csv(result, save_as, row.names = FALSE)

# 4 Report
cells <- result[result$column != "(row)", ]
gone <- setdiff(names(old), names(new))
extra <- setdiff(names(new), names(old))
words <- c("ids lost" = toString(lost),
           "columns lost" = toString(gone),
           "columns added" = toString(extra))
words[words == ""] <- "none"
report <- c(
  "rows before" = nrow(old),
  "rows after" = nrow(new),
  "people before" = length(old_ids),
  "people after" = length(new_ids),
  "people lost" = length(lost),
  "people added" = length(added),
  words,
  "cells changed" = nrow(cells),
  "empty cells that were filled" =
    sum(cells$before == ""),
  "cells that were made empty" = sum(cells$after == ""),
  "differences not in the log" = sum(!known))
cat(paste0(names(report), ": ", report, "\n"), sep = "")
