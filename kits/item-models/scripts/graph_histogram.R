# 1 Settings
file <- "counts.csv"
y_label <- "Number of students"
start <- 0
end <- 20
label_step <- 5
line_step <- 1
x_label <- "Minutes"
x_start <- 0
x_end <- 60
x_step <- 10

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
need <- c("graph", "from", "to", "count")
if (!all(need %in% names(data)))
  stop("The file needs the columns ", toString(need), ".")
if (anyNA(data[need]))
  stop("A cell is empty.")
numbers <- data[c("from", "to", "count")]
if (!all(sapply(numbers, is.numeric)))
  stop("A column of numbers holds text.")
if (min(data$count) < start || max(data$count) > end)
  stop("A value lies outside the axis.")
if (min(data$from) < x_start || max(data$to) > x_end)
  stop("A value lies outside the axis.")
if (anyDuplicated(data[c("graph", "from")]))
  stop("An interval appears twice in one graph.")
words <- c(data$graph, y_label)
words <- c(words, x_label)
if (any(grepl("[&<>]", words)))
  stop("Leave out the signs &, < and >.")
# Rows of one graph stand together.
graphs <- unique(data$graph)
data <- data[order(match(data$graph, graphs)), ]

# 3 Analyze
top <- 20
bottom <- 250
left <- 70
right <- 460
unit <- (bottom - top) / (end - start)
x_unit <- (right - left) / (x_end - x_start)
found <- NULL
for (name in graphs) {
  part <- data[data$graph == name, ]
  svg <- c(paste0(
    '<svg xmlns="http://www.w3.org/2000/svg" ',
    'viewBox="0 0 480 310" ',
    'font-family="sans-serif" font-size="14">'),
    '<rect width="480" height="310" fill="white"/>')
  for (i in 0:round((end - start) / line_step)) {
    y <- bottom - i * line_step * unit
    dark <- (i * line_step) %% label_step == 0
    svg <- c(svg, sprintf(paste0(
      '<line x1="%g" y1="%.2f" x2="%g" y2="%.2f" ',
      'stroke="%s"/>'), left, y, right, y,
      if (dark) "#777777" else "#cccccc"))
    if (dark)
      svg <- c(svg, sprintf(paste0(
        '<text class="tick" x="%g" y="%.2f" dy="5" ',
        'text-anchor="end">%g</text>'),
        left - 8, y, start + i * line_step))
  }
  for (i in 0:round((x_end - x_start) / x_step)) {
    x <- left + i * x_step * x_unit
    svg <- c(svg, sprintf(paste0(
      '<line x1="%.2f" y1="%g" x2="%.2f" y2="%g" ',
      'stroke="#777777"/>'), x, bottom, x, bottom + 5))
    svg <- c(svg, sprintf(paste0(
      '<text class="x-tick" x="%.2f" y="272" ',
      'text-anchor="middle">%g</text>'),
      x, x_start + i * x_step))
  }
  svg <- c(svg, sprintf(paste0(
    '<text x="%g" y="298" text-anchor="middle">',
    '%s</text>'), (left + right) / 2, x_label))
  for (i in seq_len(nrow(part))) {
    x <- left + (part$from[i] - x_start) * x_unit
    end_x <- left + (part$to[i] - x_start) * x_unit
    y <- bottom - (part$count[i] - start) * unit
    svg <- c(svg, sprintf(paste0(
      '<rect class="bar" x="%.2f" y="%.2f" width="%.2f" ',
      'height="%.2f" fill="#a9c3da" stroke="#222222"/>'),
      x, y, end_x - x, bottom - y))
  }
  svg <- c(svg, sprintf(paste0(
    '<text x="20" y="135" text-anchor="middle" ',
    'transform="rotate(-90 20 135)">%s</text>'), y_label))
  writeLines(c(svg, "</svg>"), paste0(name, ".svg"))
  # Read the picture again, as a reader does: from the
  # numbers on the axis and the place of each mark.
  text <- readLines(paste0(name, ".svg"))
  tick <- text[grepl('class="tick"', text)]
  y <- as.numeric(sub('.* y="([^"]*)".*', "\\1", tick))
  v <- as.numeric(sub(".*>(.*)</text>", "\\1", tick))
  y1 <- y[1]
  per <- (tail(v, 1) - v[1]) / (tail(y, 1) - y1)
  tick <- text[grepl('class="x-tick"', text)]
  x <- as.numeric(sub('.* x="([^"]*)".*', "\\1", tick))
  h <- as.numeric(sub(".*>(.*)</text>", "\\1", tick))
  x1 <- x[1]
  x_per <- (tail(h, 1) - h[1]) / (tail(x, 1) - x1)
  bars <- text[grepl('class="bar"', text)]
  x <- as.numeric(sub('.* x="([^"]*)".*', "\\1", bars))
  y <- as.numeric(sub('.* y="([^"]*)".*', "\\1", bars))
  w <- as.numeric(sub('.* width="([^"]*)".*', "\\1", bars))
  found <- rbind(found, data.frame(
    graph = name, from = round(h[1] + (x - x1) * x_per, 2),
    to = round(h[1] + (x + w - x1) * x_per, 2),
    count = round(v[1] + (y - y1) * per, 2)))
}
if (nrow(found) != nrow(data))
  stop("A bar is missing in the picture.")
for (column in c("from", "to", "count")) {
  gap <- max(abs(found[[column]] - data[[column]]))
  sideways <- column %in% c("from", "to")
  if (gap > (if (sideways) x_step else line_step) / 10)
    stop("The picture and the numbers differ.")
}

# 4 Report
write.csv(found, "read_back.csv", row.names = FALSE,
          quote = FALSE)
say <- NULL
for (name in graphs) {
  part <- data[data$graph == name, ]
  say <- rbind(say, data.frame(
    graph = name, description = paste0(
      "Histogram. The vertical axis shows ", y_label,
      ", from ", start, " to ", end, ", with a number ",
      "every ", label_step, " and a light line every ",
      line_step, ". ",
      "The horizontal axis shows ", x_label, ", from ",
      x_start, " to ", x_end, ". ",
      "Number of bars: ",
      nrow(part), ".")))
}
write.csv(say, "descriptions.csv", row.names = FALSE)
cat("graphs drawn: ", nrow(say), "\n", sep = "")
cat("bars drawn: ", nrow(data), "\n", sep = "")
cat("bars read back: ", nrow(found), "\n", sep = "")
for (i in seq_len(nrow(found))) {
  row <- sapply(found[i, ], format, digits = 6)
  cat("bar ", i, ": ", toString(row), "\n", sep = "")
}
