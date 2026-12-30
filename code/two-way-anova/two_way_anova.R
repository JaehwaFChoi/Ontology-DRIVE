# 1 Settings
file <- "study.csv"
outcome <- "posttest"
factor_a <- "method"
order_a <- "usual, practice, feedback"
factor_b <- "grade"
order_b <- "9, 10, 11"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, factor_a, factor_b) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
if (!is.numeric(data[[outcome]]))
  stop("The outcome column holds text. Clean it first.")
names_a <- trimws(strsplit(order_a, ",")[[1]])
names_b <- trimws(strsplit(order_b, ",")[[1]])
# a grade such as 9 is a name here, not a number
a <- as.character(data[[factor_a]])
b <- as.character(data[[factor_b]])
found_a <- sort(unique(a), method = "radix")
found_b <- sort(unique(b), method = "radix")
cat("groups of factor a: ", toString(found_a), "\n",
    sep = "")
cat("groups of factor b: ", toString(found_b), "\n",
    sep = "")
if (!identical(sort(names_a, method = "radix"), found_a) ||
    !identical(sort(names_b, method = "radix"), found_b))
  stop("The groups in the file are not those in order.")
used <- data.frame(y = data[[outcome]],
                   a = factor(a, levels = names_a),
                   b = factor(b, levels = names_b))
used <- na.omit(used)
n <- table(used$a, used$b)
if (min(n) < 2)
  stop("Each cell needs at least two values.")

# 3 Analyze
model <- lm(y ~ a * b, data = used,
            contrasts = list(a = contr.sum, b = contr.sum))
type1 <- anova(model)
type3 <- drop1(model, . ~ ., test = "F")
both <- lm(y ~ a + b, data = used)
only_a <- lm(y ~ a, data = used)
only_b <- lm(y ~ b, data = used)
# type 2: what each factor adds after the other one
ss <- c(deviance(only_b) - deviance(both),
        deviance(only_a) - deviance(both),
        deviance(both) - deviance(model),
        deviance(model))
df <- type1[["Df"]]
ms_within <- ss[4] / df[4]
f <- ss[1:3] / df[1:3] / ms_within
p <- pf(f, df[1:3], df[4], lower.tail = FALSE)
partial <- ss[1:3] / (ss[1:3] + ss[4])
m <- tapply(used$y, list(used$a, used$b), mean)
s <- tapply(used$y, list(used$a, used$b), sd)

# 4 Report
cat("factor a: ", factor_a, "\n", sep = "")
cat(paste0("a ", seq_along(names_a), ": ", names_a, "\n"),
    sep = "")
cat("factor b: ", factor_b, "\n", sep = "")
cat(paste0("b ", seq_along(names_b), ": ", names_b, "\n"),
    sep = "")
cat("sums of squares for a and b: type 2\n")
result <- c("left out" = nrow(data) - nrow(used))
for (i in seq_along(names_a)) {
  for (j in seq_along(names_b)) {
    cell <- paste0("a", i, " b", j)
    result[paste("n", cell)] <- n[i, j]
    result[paste("mean", cell)] <- m[i, j]
    result[paste("sd", cell)] <- s[i, j]
  }
}
effects <- c("a", "b", "a by b")
for (i in 1:3) {
  result[paste("SS", effects[i])] <- ss[i]
  result[paste("df", effects[i])] <- df[i]
  result[paste("F", effects[i])] <- f[i]
  result[paste("p", effects[i])] <- p[i]
  result[paste("partial eta squared", effects[i])] <-
    partial[i]
}
result["SS within"] <- ss[4]
result["df within"] <- df[4]
result["MS within"] <- ms_within
for (i in 1:3) {
  result[paste("type 1 F", effects[i])] <-
    type1[i, "F value"]
  result[paste("type 3 F", effects[i])] <-
    type3[i + 1, "F value"]
}
# the effect of a inside each group of b
df_a <- length(names_a) - 1
for (j in seq_along(names_b)) {
  middle <- sum(n[, j] * m[, j]) / sum(n[, j])
  ss_a <- sum(n[, j] * (m[, j] - middle)^2)
  f_a <- ss_a / df_a / ms_within
  result[paste0("F of a in b", j)] <- f_a
  result[paste0("p of a in b", j)] <-
    pf(f_a, df_a, df[4], lower.tail = FALSE)
}
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
