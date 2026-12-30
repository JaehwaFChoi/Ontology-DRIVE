# 1 Settings
file <- "study.csv"
across <- "practice_minutes"
up <- "posttest"
group <- "method"
groups <- c("usual", "practice", "feedback")
name_across <- "Practice time (minutes)"
name_up <- "Posttest score (0 to 20)"
save_as <- "scatter.png"

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
if (!all(c(across, up, group) %in% names(data)))
  stop("A column in the settings is not in the file.")
for (c1 in c(across, up))
  if (!is.numeric(data[[c1]]))
    stop("A number column holds text. Clean it first.")
if (!all(groups %in% data[[group]]))
  stop("A group in the settings is not in the data.")
data <- data[data[[group]] %in% groups, ]
there <- complete.cases(data[c(across, up)])
pairs <- data[there, ]
parts <- lapply(groups, function(g)
  pairs[pairs[[group]] == g, ])
if (min(sapply(parts, nrow)) < 3)
  stop("Each group needs at least three people.")

# 3 Analyze
r_all <- cor(pairs[[across]], pairs[[up]])
r_in <- sapply(parts, function(p)
  cor(p[[across]], p[[up]]))
far <- pairs[which.max(pairs[[across]]), ]
png(save_as, 1200, 800, res = 200)
par(mar = c(4, 4, 1, 1))
kind <- match(pairs[[group]], groups)
plot(pairs[[across]], pairs[[up]], pch = kind,
     col = kind, xlab = name_across, ylab = name_up)
legend("bottomright", groups, pch = seq_along(groups),
       col = seq_along(groups), title = group)
invisible(dev.off())

# 4 Report
cat("people in the graph: ", nrow(pairs), "\n", sep = "")
cat("people left out: ", nrow(data) - nrow(pairs), "\n",
    sep = "")
cat(sprintf("correlation, everyone: %.6g\n", r_all))
for (i in seq_along(parts)) {
  p <- parts[[i]]
  cat("group ", i, ": ", groups[i], "\n", sep = "")
  cat("n ", i, ": ", nrow(p), "\n", sep = "")
  cat(sprintf("correlation %d: %.6g\n", i, r_in[i]))
  cat(sprintf("mean across %d: %.6g\n", i,
              mean(p[[across]])))
  cat(sprintf("mean up %d: %.6g\n", i, mean(p[[up]])))
}
cat(sprintf("farthest right, across: %.6g\n",
            far[[across]]))
cat(sprintf("farthest right, up: %.6g\n", far[[up]]))
