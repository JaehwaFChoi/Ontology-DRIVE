# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
order <- "usual, practice, feedback"
plan_first <- "usual"      # the comparison planned in
plan_second <- "feedback"  # advance; no plan: "" and ""

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
if ("id" %in% names(data) && anyDuplicated(data$id))
  stop("An id appears twice. Are these repeated scores?")
if (!is.numeric(data[[outcome]]))
  stop("The outcome column holds text. Clean it first.")
label <- trimws(strsplit(order, ",")[[1]])
data[[group]] <- as.character(data[[group]])
found <- sort(unique(data[[group]]), method = "radix")
cat("groups in the file: ", toString(found), "\n", sep = "")
if (!identical(sort(label, method = "radix"), found))
  stop("The groups in the file are not those in order.")
if (length(label) < 3)
  stop("Two groups: use the entry two-means.")
plan <- c(plan_first, plan_second)
plan <- plan[plan != ""]
if (length(plan) == 1 || !all(plan %in% label))
  stop("The planned groups are not in order.")
part <- factor(data[[group]], levels = label)
used <- !is.na(data[[outcome]]) & !is.na(part)
x <- data[[outcome]][used]
part <- part[used]
n <- tapply(x, part, length, default = 0)
if (min(n) < 2)
  stop("Each group needs at least two values.")
s <- tapply(x, part, sd)
if (max(s) == 0)
  stop("The values in each group are all the same.")

# 3 Analyze
model <- aov(x ~ part)
parts <- summary(model)[[1]]
ss <- parts[["Sum Sq"]]
df <- parts[["Df"]]
ms <- parts[["Mean Sq"]]
eta <- ss[1] / sum(ss)
omega <- (ss[1] - df[1] * ms[2]) / (sum(ss) + ms[2])
far <- abs(x - ave(x, part))
levene <- anova(lm(far ~ part))
welch <- oneway.test(x ~ part)
tukey <- TukeyHSD(model)$part
m <- tapply(x, part, mean)

# 4 Report
total <- table(factor(data[[group]], levels = label))
result <- c()
for (i in seq_along(label)) {
  cat("group ", i, ": ", label[i], "\n", sep = "")
  result[paste("n", i)] <- n[i]
  result[paste("missing", i)] <- total[i] - n[i]
  result[paste("mean", i)] <- m[i]
  result[paste("sd", i)] <- s[i]
}
result <- c(result,
  "SS between" = ss[1], "SS within" = ss[2],
  "df between" = df[1], "df within" = df[2],
  "MS between" = ms[1], "MS within" = ms[2],
  "F" = parts[1, "F value"], "p" = parts[1, "Pr(>F)"],
  "eta squared" = eta, "omega squared" = omega,
  "Levene F" = levene[1, "F value"],
  "Levene p" = levene[1, "Pr(>F)"],
  "Welch F" = unname(welch$statistic),
  "Welch df within" = unname(welch$parameter[2]),
  "Welch p" = welch$p.value)
row <- 0
for (i in 1:(length(label) - 1)) {
  for (j in (i + 1):length(label)) {
    row <- row + 1  # the order of the rows of TukeyHSD
    pair <- paste0("(", j, " - ", i, ")")
    result[paste("difference", pair)] <- tukey[row, 1]
    result[paste("Tukey lower", pair)] <- tukey[row, 2]
    result[paste("Tukey upper", pair)] <- tukey[row, 3]
    result[paste("Tukey p", pair)] <- tukey[row, 4]
  }
}
if (length(plan) == 2) {
  d <- m[[plan[2]]] - m[[plan[1]]]
  se <- sqrt(ms[2] * sum(1 / n[plan]))
  margin <- qt(0.975, df[2]) * se
  result["planned difference"] <- d
  result["planned 95% lower"] <- d - margin
  result["planned 95% upper"] <- d + margin
  result["planned t"] <- d / se
  result["planned p"] <- 2 * pt(-abs(d / se), df[2])
}
cat(sprintf("%s: %.6g\n", names(result), result), sep = "")
