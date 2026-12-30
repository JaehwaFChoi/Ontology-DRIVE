# 1 Settings
file <- "test_answers.csv"
column <- "time"
rows <- "posttest"
key_file <- "test_items.csv"
key_column <- "key_B"
options <- "ABCD"
share <- 0.27

# 2 Read and check
data <- read.csv(file, colClasses = "character",
                 na.strings = c("", "NA"))
plan <- read.csv(key_file, colClasses = "character")
if (!all(c("item", key_column) %in% names(plan)))
  stop("The key file needs the columns item and ",
       key_column, ".")
if (column != "") {
  if (!column %in% names(data))
    stop("A column in the settings is not in the file.")
  data <- data[data[[column]] %in% rows, ]
}
if (nrow(data) < 10)
  stop("There are fewer than 10 students.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Choose one test at a time.")
items <- plan$item
if (!all(items %in% names(data)))
  stop("An item of the key is not in the file.")
if (length(items) < 3)
  stop("There are fewer than 3 items.")
key <- plan[[key_column]]
letter <- strsplit(options, "")[[1]]
if (!all(key %in% letter))
  stop("A key is not one of the options.")
answers <- as.matrix(data[items])
if (!all(answers %in% c(letter, NA)))
  stop("An answer is not one of the options.")

# 3 Analyze
right <- t(t(answers) == key)
right[is.na(right)] <- FALSE
right <- right + 0
total <- rowSums(right)
n <- nrow(right)
k <- length(items)
# High and low group: a share of the students at each end,
# and everyone who has the same total as the last of them.
size <- floor(share * n + 0.5)
ranked <- sort(total)
high <- total >= ranked[n - size + 1]
low <- total <= ranked[size]
table <- data.frame(item = items, key = key)
table$difficulty <- colMeans(right)
table$discrimination <- colMeans(right[high, ]) -
  colMeans(right[low, ])
table$"rest correlation" <- sapply(1:k, function(i)
  if (sd(right[, i]) > 0)
    cor(right[, i], total - right[, i]) else NA)
spread <- apply(right, 2, var)
alpha <- k / (k - 1) * (1 - sum(spread) / var(total))
table$"alpha without" <- sapply(1:k, function(i)
  (k - 1) / (k - 2) * (1 - (sum(spread) - spread[i]) /
                         var(total - right[, i])))
counts <- NULL
for (i in 1:k) for (option in letter) {
  chose <- answers[, i] %in% option
  counts <- rbind(counts, data.frame(
    item = items[i], option,
    key = if (option == key[i]) "key" else "",
    n = sum(chose), all = mean(chose),
    high = mean(chose[high]), low = mean(chose[low])))
}
wrong <- counts$key == ""
names <- paste(counts$item, counts$option)

# 4 Report
write.csv(table, "item_table.csv", row.names = FALSE)
write.csv(counts, "option_table.csv", row.names = FALSE)
cat("students: ", n, "\n", sep = "")
cat("items: ", k, "\n", sep = "")
cat("answers left blank: ", sum(is.na(answers)), "\n",
    sep = "")
cat(sprintf("mean score: %.6g\n", mean(total)))
cat(sprintf("sd of scores: %.6g\n", sd(total)))
cat(sprintf("alpha: %.6g\n", alpha))
cat(sprintf("standard error of measurement: %.6g\n",
            sd(total) * sqrt(1 - alpha)))
cat("high group, students: ", sum(high), "\n", sep = "")
cat("low group, students: ", sum(low), "\n", sep = "")
for (label in names(table)[-(1:2)]) {
  value <- sprintf("%.6g", table[[label]])
  value[is.na(table[[label]])] <- "none"
  cat(paste0(label, " ", 1:k, ": ", value, "\n"), sep = "")
}
weak <- items[which(table$"rest correlation" < 0.2)]
rare <- names[wrong & counts$all < 0.05]
odd <- names[wrong & counts$high > counts$low]
if (length(weak) == 0) weak <- "none"
if (length(rare) == 0) rare <- "none"
if (length(odd) == 0) odd <- "none"
cat("items with a rest correlation below 0.2: ",
    toString(weak), "\n", sep = "")
cat("wrong options chosen by fewer than 5 in 100: ",
    toString(rare), "\n", sep = "")
cat("wrong options the high group chose more often: ",
    toString(odd), "\n", sep = "")
