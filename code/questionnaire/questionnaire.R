# 1 Settings
file <- "study.csv"
items <- c("c1", "c2", "c3", "c4",
           "c5", "c6", "c7", "c8")
turned <- c("c3", "c6", "c8")
lowest <- 1
highest <- 5
needed <- 6

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(items %in% names(data)))
  stop("An item in the settings is not in the file.")
if (!all(turned %in% items))
  stop("A turned item is not in the list of items.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. One row for each person.")
raw <- data[items]
if (!all(sapply(raw, is.numeric)))
  stop("An item holds text. Store answers as numbers.")
if (any(raw < lowest | raw > highest, na.rm = TRUE))
  stop("An answer lies outside of the scale.")
raw <- raw[rowSums(!is.na(raw)) > 0, ]

# 3 Analyze
scored <- raw
for (i in turned)
  scored[[i]] <- lowest + highest - raw[[i]]
full <- na.omit(scored)
k <- length(items)
spread <- diag(var(full))
total <- rowSums(full)
alpha <- k / (k - 1) * (1 - sum(spread) / var(total))
rows <- c()
for (i in items) {
  rest <- total - full[[i]]
  others <- sum(spread) - spread[[i]]
  rows[paste(i, "mean")] <- mean(full[[i]])
  rows[paste(i, "sd")] <- sd(full[[i]])
  rows[paste(i, "with the rest")] <- cor(full[[i]], rest)
  rows[paste("alpha without", i)] <-
    (k - 1) / (k - 2) * (1 - others / var(rest))
}
enough <- rowSums(!is.na(scored)) >= needed
score <- rowMeans(scored[enough, ], na.rm = TRUE)
whole <- na.omit(raw)
same <- rowSums(whole == whole[[1]]) == k

# 4 Report
cat("turned items: ", toString(turned), "\n", sep = "")
result <- c(
  "people with answers" = nrow(raw),
  "all items answered" = nrow(full),
  "missing answers" = sum(is.na(raw)),
  "same answer to every item" = sum(same),
  rows,
  "alpha" = alpha,
  "people with a score" = sum(enough),
  "score mean" = mean(score),
  "score sd" = sd(score)
)
for (label in names(result))
  cat(label, ": ", signif(result[[label]], 6), "\n",
      sep = "")
