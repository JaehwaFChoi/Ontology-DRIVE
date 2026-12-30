# 1 Settings
file <- "study.csv"
outcome <- "passed"
yes <- "yes"
group <- "method"
first <- "usual"
second <- "feedback"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"),
                 colClasses = "character")
if (!all(c(outcome, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Count each person once.")
found <- sort(unique(data[[group]]), method = "radix")
answers <- sort(unique(data[[outcome]]), method = "radix")
cat("groups in the file: ", toString(found), "\n", sep = "")
cat("answers in the file: ", toString(answers), "\n",
    sep = "")
if (!all(c(first, second) %in% found))
  stop("A group in the settings is not in the data.")
if (!yes %in% answers)
  stop("The answer in the settings is not in the data.")
if (length(answers) > 2)
  stop("More than two answers: use the entry chi-square.")
all_1 <- data[[outcome]][data[[group]] %in% first]
all_2 <- data[[outcome]][data[[group]] %in% second]
n <- c(sum(!is.na(all_1)), sum(!is.na(all_2)))
if (min(n) < 2)
  stop("Each group needs at least two answers.")
count <- c(sum(all_1 %in% yes), sum(all_2 %in% yes))
if (sum(count) %in% c(0, sum(n)))
  stop("Everybody gave the same answer.")

# 3 Analyze
p <- count / n
difference <- p[2] - p[1]
# prop.test takes group 1 minus group 2: second group first
plain <- suppressWarnings(
  prop.test(count[2:1], n[2:1], correct = FALSE))
corrected <- suppressWarnings(
  prop.test(count[2:1], n[2:1], correct = TRUE))
z <- sign(difference) * sqrt(plain$statistic)
table <- cbind(count, n - count)
fisher <- fisher.test(table)

# 4 Report
cat("group 1: ", first, "\n", sep = "")
cat("group 2: ", second, "\n", sep = "")
cat("counted answer: ", yes, "\n", sep = "")
result <- c(
  "n 1" = n[1], "n 2" = n[2],
  "missing 1" = length(all_1) - n[1],
  "missing 2" = length(all_2) - n[2],
  "count 1" = count[1], "count 2" = count[2],
  "proportion 1" = p[1], "proportion 2" = p[2],
  "difference (2 - 1)" = difference,
  "95% lower" = plain$conf.int[1],
  "95% upper" = plain$conf.int[2],
  "z" = unname(z), "p" = plain$p.value,
  "z squared" = unname(plain$statistic),
  "corrected z squared" = unname(corrected$statistic),
  "corrected p" = corrected$p.value,
  "Fisher p" = fisher$p.value,
  "smallest count" = min(table))
if (p[1] > 0)
  result["ratio (2 / 1)"] <- p[2] / p[1]
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
