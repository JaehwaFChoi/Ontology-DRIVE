# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
highest <- 20
start <- 7

# 2 Read and check
data <- read.csv(file, colClasses = "character",
                 na.strings = character(0),
                 check.names = FALSE, encoding = "UTF-8")
if (!all(c(outcome, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
names <- sort(setdiff(data[[group]], ""), method = "radix")
if (length(names) < 2)
  stop("The file needs at least two groups.")
score <- suppressWarnings(as.numeric(data[[outcome]]))
if (any(is.na(score) & data[[outcome]] != ""))
  stop("The outcome column holds text. Clean it first.")
if (min(score, na.rm = TRUE) < 0 ||
    max(score, na.rm = TRUE) > highest)
  stop("A score is outside 0 to the highest score.")
usable <- which(!is.na(score) & data[[group]] != "")
empty <- which(data[[outcome]] == "")
if (length(usable) < 20 || length(empty) == 0)
  stop("The file needs 20 scores and ",
       "an empty cell in the outcome.")

# 3 Analyze
x <- start
rows <- c()
while (length(rows) < 7) {
  x <- (x * 16807) %% 2147483647
  row <- usable[x %% length(usable) + 1]
  if (!(row %in% rows)) rows <- c(rows, row)
}
x <- (x * 16807) %% 2147483647
rows <- c(rows, empty[x %% length(empty) + 1])
old <- score[rows]
name <- data[[group]][rows]
others <- setdiff(names, name[6])
within <- highest - old[5]
if (within == old[5]) within <- within - 1
what <- c("a group name without its last letter",
          "a score above the highest score",
          "999 typed over a score",
          "a word after the score",
          "another possible score",
          "another group",
          "the whole row twice",
          "0 typed for an empty cell")
column <- c(group, outcome, outcome, outcome, outcome,
            group, "(row)", outcome)
now <- c(substr(name[1], 1, nchar(name[1]) - 1),
         format(old[2] + highest + 1), "999",
         paste(data[[outcome]][rows[4]], "points"),
         format(within), others[1], "twice", "0")
was <- rep("once", 8)
planted <- data
for (k in setdiff(1:8, 7)) {
  was[k] <- data[rows[k], column[k]]
  planted[rows[k], column[k]] <- now[k]
}
place <- c(seq_len(nrow(data)), rows[7])
place <- place[order(data[place, 1], method = "radix")]
planted <- planted[place, ]
hidden <- data.frame(line = match(rows, place) + 1,
                     column, was, now, what)
write.csv(planted, "planted.csv", row.names = FALSE)
write.csv(hidden, "planted_key.csv", row.names = FALSE)

# 4 Report
cat("rows before: ", nrow(data), "\n", sep = "")
cat("rows after: ", nrow(planted), "\n", sep = "")
cat("errors planted: ", nrow(hidden), "\n", sep = "")
cat("check number: ", sum(1:8 * hidden$line), "\n",
    sep = "")
cat("look for the errors in: planted.csv\n")
cat("open only afterwards: planted_key.csv\n")
