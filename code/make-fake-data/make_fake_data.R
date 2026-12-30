# 1 Settings
file <- "columns.csv"
rows <- 12
start <- 1
save_as <- "fake.csv"

# 2 Read and check
plan <- read.csv(file, colClasses = "character")
if (!identical(names(plan), c("column", "kind",
                              "values", "empty"))) {
  stop("The first line must be: ",
       "column,kind,values,empty", call. = FALSE)
}
if (any(is.na(plan)) || any(plan == "")) {
  stop("A cell of the list is empty.", call. = FALSE)
}
if (any(duplicated(plan$column))) {
  stop("A column name appears twice.", call. = FALSE)
}
kinds <- c("id", "group", "whole", "decimal")
if (!all(plan$kind %in% kinds)) {
  stop("A kind must be one of: ",
       paste(kinds, collapse = ", "), call. = FALSE)
}
for (c in which(plan$kind %in% kinds[3:4])) {
  ends <- as.numeric(strsplit(plan$values[c], ";")[[1]])
  if (length(ends) != 2 || ends[1] > ends[2]) {
    stop("Give ", plan$column[c], " two numbers, ",
         "lowest;highest", call. = FALSE)
  }
}

# 3 Analyze
number <- start
fake <- matrix("", rows, nrow(plan))
for (r in 1:rows) {
  for (c in 1:nrow(plan)) {
    # two draws between 0 and 1
    number <- (number * 16807) %% 2147483647
    draw <- number / 2147483647
    number <- (number * 16807) %% 2147483647
    gap <- number / 2147483647
    kind <- plan$kind[c]
    parts <- strsplit(plan$values[c], ";")[[1]]
    if (kind == "id") {
      value <- sprintf("%s%03d", parts[1], r)
    } else if (kind == "group") {
      value <- parts[floor(draw * length(parts)) + 1]
    } else if (kind == "whole") {
      ends <- as.numeric(parts)
      size <- ends[2] - ends[1] + 1
      value <- as.character(ends[1] + floor(draw * size))
    } else {
      ends <- as.numeric(parts)
      size <- ends[2] - ends[1]
      value <- sprintf("%.2f", ends[1] + draw * size)
    }
    if (gap < as.numeric(plan$empty[c])) value <- ""
    fake[r, c] <- value
  }
}
fake <- as.data.frame(fake)
names(fake) <- plan$column

# 4 Report
write.csv(fake, save_as, row.names = FALSE,
          quote = FALSE)
cat("saved as: ", save_as, "\n", sep = "")
cat("rows: ", rows, "\n", sep = "")
cat("columns: ", nrow(plan), "\n", sep = "")
cat("empty cells: ", sum(fake == ""), "\n", sep = "")
cat("the rows, to copy:\n")
cat(readLines(save_as), sep = "\n")
