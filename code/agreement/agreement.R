# 1 Settings
file <- "two_coders.csv"
codebook <- "codebook.csv"
first <- "coder_a"
second <- "coder_b"

# 2 Read and check
data <- read.csv(file, colClasses = "character",
                 na.strings = c("", "NA"))
codes <- read.csv(codebook, colClasses = "character")$code
if (!all(c("id", first, second) %in% names(data)))
  stop("A column in the settings is not in the file.")
if (anyDuplicated(data$id))
  stop("An id appears twice. Give each answer one row.")
used <- na.omit(c(data[[first]], data[[second]]))
unknown <- sort(setdiff(used, codes), method = "radix")
if (length(unknown) > 0)
  stop("Not a code of the codebook: ", toString(unknown))
both <- data[!is.na(data[[first]]) &
               !is.na(data[[second]]), ]
a <- factor(both[[first]], levels = codes)
b <- factor(both[[second]], levels = codes)
n <- nrow(both)
if (n < 2)
  stop("Fewer than two answers have both codes.")
if (length(unique(c(both[[first]], both[[second]]))) == 1)
  stop("Both used one and the same code. No kappa.")

# 3 Analyze
table <- table(a, b)
p <- unclass(table) / n
row <- rowSums(p)
column <- colSums(p)
agree <- sum(diag(p))
chance <- sum(row * column)
kappa <- (agree - chance) / (1 - chance)
# standard error of kappa for a large number of answers
sums <- outer(column, row, "+")
part_1 <- sum(diag(p) * (1 - (row + column) *
                           (1 - kappa))^2)
part_2 <- (1 - kappa)^2 *
  (sum(p * sums^2) - sum(diag(p) * (row + column)^2))
part_3 <- (kappa - chance * (1 - kappa))^2
error <- sqrt(max(part_1 + part_2 - part_3, 0) / n) /
  (1 - chance)

# 4 Report
cat("first: ", first, "\n", sep = "")
cat("second: ", second, "\n", sep = "")
result <- c(
  "answers in the file" = nrow(data),
  "answers with both codes" = n,
  "answers with the same code" = sum(diag(table)),
  "agreement" = agree,
  "agreement by chance" = chance,
  "kappa" = kappa,
  "95% lower" = kappa - 1.96 * error,
  "95% upper" = min(kappa + 1.96 * error, 1))
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
cat(sprintf("code %s: first %d, second %d, both %d\n",
            codes, as.integer(rowSums(table)),
            as.integer(colSums(table)),
            as.integer(diag(table))), sep = "")
pairs <- unclass(table) + t(unclass(table))
pairs[!upper.tri(pairs)] <- 0
most <- max(pairs)
if (most > 0) {
  at <- which(t(pairs) == most, arr.ind = TRUE)
  cat("mixed up most, ", most, " times: ",
      paste(codes[at[, 2]], "and", codes[at[, 1]],
            collapse = "; "), "\n", sep = "")
}
