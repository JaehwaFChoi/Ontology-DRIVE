# 1 Settings
file <- "study.csv"
person <- "id"
occasions <- "pretest, posttest, followup"
group <- "method"  # to count who is missing; none: ""

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
label <- trimws(strsplit(occasions, ",")[[1]])
needed <- c(person, label, group[group != ""])
if (!all(needed %in% names(data)))
  stop("A column in the settings is not in the file.")
if (anyDuplicated(data[[person]]))
  stop("A person has more than one row. ",
       "Make one row for each person first.")
if (!all(sapply(data[label], is.numeric)))
  stop("An occasion holds text. Clean it first.")
if (length(label) < 3)
  stop("Two occasions: use the entry paired-means.")
complete <- complete.cases(data[label])
wide <- data[complete, ]
out <- data[!complete, ]
if (nrow(wide) <= length(label))
  stop("Too few people have every score.")

# 3 Analyze
n <- nrow(wide)
k <- length(label)
y <- as.matrix(wide[label])
# the long table: one row for each score
long <- data.frame(
  person = factor(rep(wide[[person]], times = k)),
  occasion = factor(rep(label, each = n), levels = label),
  score = as.vector(y))
model <- aov(score ~ occasion + Error(person), data = long)
people <- summary(model)[["Error: person"]][[1]]
within <- summary(model)[["Error: Within"]][[1]]
ss <- within[["Sum Sq"]]
df <- within[["Df"]]
f <- within[1, "F value"]
partial <- ss[1] / sum(ss)
# what is left when people and occasions are taken out
rest <- sweep(y - rowMeans(y), 2, colMeans(y)) + mean(y)
s <- crossprod(rest)
gg <- sum(diag(s))^2 / (df[1] * sum(s^2))
hf <- (n * df[1] * gg - 2) / (df[1] * (n - 1 - df[1] * gg))
hf <- min(1, hf)
gg_p <- pf(f, df[1] * gg, df[2] * gg, lower.tail = FALSE)
hf_p <- pf(f, df[1] * hf, df[2] * hf, lower.tail = FALSE)

# 4 Report
cat(paste0("occasion ", 1:k, ": ", label, "\n"), sep = "")
result <- c(
  "people in the file" = nrow(data),
  "people with every score" = n,
  "people left out" = nrow(out),
  "rows in the long table" = nrow(long),
  "people in the long table" = nlevels(long$person))
for (i in 1:k) {
  result[paste("mean", i)] <- mean(y[, i])
  result[paste("sd", i)] <- sd(y[, i])
}
result <- c(result,
  "SS occasions" = ss[1],
  "SS people" = people[1, "Sum Sq"],
  "SS error" = ss[2], "df occasions" = df[1],
  "df error" = df[2], "F" = f,
  "p without correction" = within[1, "Pr(>F)"],
  "Greenhouse-Geisser epsilon" = gg,
  "df occasions (GG)" = df[1] * gg,
  "df error (GG)" = df[2] * gg, "p (GG)" = gg_p,
  "Huynh-Feldt epsilon" = hf, "p (HF)" = hf_p,
  "partial eta squared" = partial)
pairs <- k * (k - 1) / 2
for (i in 1:(k - 1)) {
  for (j in (i + 1):k) {
    pair <- paste0("(", j, " - ", i, ")")
    test <- t.test(y[, j], y[, i], paired = TRUE,
                   conf.level = 1 - 0.05 / pairs)
    result[paste("change", pair)] <- test$estimate
    result[paste("Bonferroni lower", pair)] <-
      test$conf.int[1]
    result[paste("Bonferroni upper", pair)] <-
      test$conf.int[2]
    result[paste("t", pair)] <- test$statistic
    result[paste("Bonferroni p", pair)] <-
      min(1, pairs * test$p.value)
  }
}
for (i in 1:k) {
  there <- out[[label[i]]]
  there <- there[!is.na(there)]
  result[paste("left out, with score", i)] <- length(there)
  if (length(there) > 0)
    result[paste("left out, mean", i)] <- mean(there)
}
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
if (group != "") {
  for (name in sort(unique(as.character(data[[group]])),
                    method = "radix")) {
    there <- y[wide[[group]] %in% name, , drop = FALSE]
    cat(name, ", with every score: ", nrow(there), "\n",
        name, ", left out: ", sum(out[[group]] %in% name),
        "\n", sep = "")
    cat(sprintf("%s, mean %d: %.6g\n", name, 1:k,
                colMeans(there)), sep = "")
  }
}
