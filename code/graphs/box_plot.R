# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
groups <- c("usual", "practice", "feedback")
name <- "Posttest score (0 to 20)"
save_as <- "box_plot.png"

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

# 3 Analyze
rows <- lapply(values, function(x) {
  q <- unname(quantile(x, c(0.25, 0.5, 0.75)))
  reach <- 1.5 * (q[3] - q[1])
  inside <- x[x >= q[1] - reach & x <= q[3] + reach]
  c("n" = length(x), "lowest" = min(x),
    "lower whisker ends at" = min(inside),
    "first quartile" = q[1], "median" = q[2],
    "third quartile" = q[3],
    "upper whisker ends at" = max(inside),
    "highest" = max(x),
    "values beyond the whiskers" =
      length(x) - length(inside))
})
boxes <- list(stats = sapply(rows, function(b) b[3:7]),
              n = lengths(values), names = groups)
png(save_as, 1200, 800, res = 200)
par(mar = c(3, 4, 1, 1))
bxp(boxes, ylab = name, boxwex = 0.6, outline = FALSE,
    ylim = range(unlist(values)))
for (i in seq_along(values)) {
  x <- values[[i]]
  side <- ((seq_along(x) - 1) %% 9 - 4) * 0.05
  points(i + side, x, pch = 16, cex = 0.5,
         col = "gray40")
}
invisible(dev.off())

# 4 Report
for (i in seq_along(groups)) {
  cat("group ", i, ": ", groups[i], "\n", sep = "")
  cat(sprintf("%s %d: %.6g\n", names(rows[[i]]), i,
              rows[[i]]), sep = "")
}
