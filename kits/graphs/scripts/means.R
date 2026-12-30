# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
groups <- c("usual", "practice", "feedback")
name <- "Posttest score (0 to 20)"
axis_from <- 0
axis_to <- 20
save_as <- "means.png"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(outcome, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
if (!is.numeric(data[[outcome]]))
  stop("The outcome column holds text. Clean it first.")
if (!all(groups %in% data[[group]]))
  stop("A group in the settings is not in the data.")
values <- split(data[[outcome]],
                factor(data[[group]], groups))
values <- lapply(values, function(x) x[!is.na(x)])
if (min(lengths(values)) < 2)
  stop("Each group needs at least two values.")
if (min(unlist(values)) < axis_from ||
    max(unlist(values)) > axis_to)
  stop("A value lies outside the axis.")

# 3 Analyze
rows <- lapply(values, function(x) {
  se <- sd(x) / sqrt(length(x))
  reach <- qt(0.975, length(x) - 1) * se
  c("n" = length(x), "mean" = mean(x), "sd" = sd(x),
    "standard error" = se,
    "95% lower" = mean(x) - reach,
    "95% upper" = mean(x) + reach)
})
png(save_as, 1200, 800, res = 200)
par(mar = c(3, 4, 2, 1))
plot(NULL, xlim = c(0.5, length(groups) + 0.5),
     ylim = c(axis_from, axis_to), xaxt = "n",
     xlab = "", ylab = name, font.main = 1,
     main = "Dot: mean. Line: 95% interval of the mean.")
axis(1, seq_along(groups), groups)
for (i in seq_along(values)) {
  x <- values[[i]]
  side <- ((seq_along(x) - 1) %% 9 - 4) * 0.05
  points(i + side, x, pch = 16, cex = 0.5, col = "gray70")
  segments(i, rows[[i]]["95% lower"],
           i, rows[[i]]["95% upper"], lwd = 3)
  points(i, rows[[i]]["mean"], pch = 16, cex = 1.3)
}
invisible(dev.off())

# 4 Report
for (i in seq_along(groups)) {
  cat("group ", i, ": ", groups[i], "\n", sep = "")
  cat(sprintf("%s %d: %.6g\n", names(rows[[i]]), i,
              rows[[i]]), sep = "")
}
