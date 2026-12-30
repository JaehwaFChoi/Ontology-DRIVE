# 1 Settings
file <- "study.csv"
outcome <- "posttest"
group <- "method"
groups <- c("usual", "practice", "feedback")
name <- "Posttest score (0 to 20)"
width <- 2
save_as <- "histogram.png"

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
low <- floor(min(unlist(values)) / width) * width
high <- max(unlist(values))
bars <- (high - low) %/% width + 1
edges <- low + width * (0:bars)
shapes <- lapply(values, hist, breaks = edges,
                 right = FALSE, plot = FALSE)
counts <- lapply(shapes, function(h) h$counts)
png(save_as, 1200, 380 * length(groups), res = 200)
par(mfrow = c(length(groups), 1), mar = c(4, 4, 2, 1))
for (i in seq_along(groups)) {
  plot(shapes[[i]], main = groups[i], xlab = name,
       ylab = "People", col = "lightgray",
       ylim = c(0, max(unlist(counts))), xaxt = "n")
  axis(1, edges[seq(1, bars + 1, bars %/% 15 + 1)])
}
invisible(dev.off())

# 4 Report
cat("each bar begins at: ",
    toString(edges[-length(edges)]), "\n", sep = "")
for (i in seq_along(groups)) {
  cat("group ", i, ": ", groups[i], "\n", sep = "")
  cat("n ", i, ": ", length(values[[i]]), "\n", sep = "")
  cat("people in each bar ", i, ": ",
      toString(counts[[i]]), "\n", sep = "")
  cat(sprintf("mean %d: %.6g\n", i, mean(values[[i]])))
  cat(sprintf("median %d: %.6g\n", i,
              median(values[[i]])))
}
