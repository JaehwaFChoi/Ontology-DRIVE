# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
first <- "usual"
second <- "feedback"
known <- "pretest"
lower_by <- 3

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, group, known) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Clean first.")
for (c1 in c(outcome, known))
  if (!is.numeric(data[[c1]]))
    stop("A number column holds text. Clean it first.")
names <- sort(unique(data[[group]]))
if (!all(c(first, second) %in% names))
  stop("A group in the settings is not in the data.")
if (!anyNA(data[[outcome]]))
  stop("No value of the outcome is missing.")
cat("groups in the file: ", toString(names), "\n", sep = "")
in_1 <- data[[group]] %in% first
in_2 <- data[[group]] %in% second
gone <- is.na(data[[outcome]])
if (min(sum(in_1 & !gone), sum(in_2 & !gone)) < 2)
  stop("Each group needs at least two values.")

# 3 Analyze
everyone <- data[[outcome]]
complete <- ifelse(complete.cases(data), everyone, NA)
filled <- ifelse(gone, mean(everyone, na.rm = TRUE),
                 everyone)
ways <- list("values we have" = everyone,
             "complete rows only" = complete,
             "mean filled in" = filled)
result <- c(
  "people 1" = sum(in_1), "people 2" = sum(in_2),
  "missing 1" = sum(gone[in_1]),
  "missing 2" = sum(gone[in_2]),
  "percent missing 1" = 100 * mean(gone[in_1]),
  "percent missing 2" = 100 * mean(gone[in_2]),
  "missing, all groups" = sum(gone),
  "known mean, outcome there" =
    mean(data[[known]][!gone], na.rm = TRUE),
  "known mean, outcome missing" =
    mean(data[[known]][gone], na.rm = TRUE))
for (way in names(ways)) {
  x1 <- na.omit(ways[[way]][in_1])
  x2 <- na.omit(ways[[way]][in_2])
  test <- t.test(x2, x1)
  new <- c(length(x1), length(x2), sd(x1), sd(x2),
           mean(x2) - mean(x1), test$conf.int)
  names(new) <- paste0(
    c("n 1", "n 2", "sd 1", "sd 2", "difference",
      "95% lower", "95% upper"), ", ", way)
  result <- c(result, new)
}
x1 <- everyone[in_1]
x2 <- everyone[in_2]
worse <- ifelse(is.na(x2),
                mean(x2, na.rm = TRUE) - lower_by, x2)
result["difference, if the missing of group 2 are lower"
       ] <- mean(worse) - mean(x1, na.rm = TRUE)

# 4 Report
cat("group 1: ", first, "\n", sep = "")
cat("group 2: ", second, "\n", sep = "")
cat("each difference: group 2 minus group 1\n")
cat("known column: ", known, "\n", sep = "")
cat("filled in with: mean of all groups\n")
cat("points lower for the missing of group 2: ",
    sprintf("%.6g", lower_by), "\n", sep = "")
holes <- colSums(is.na(data))
holes <- holes[holes > 0]
cat("missing in each column: ",
    toString(paste(names(holes), holes)), "\n", sep = "")
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
