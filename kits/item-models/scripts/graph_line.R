# 1 Settings
file <- "lines.csv"
y_label <- "Height in cm"
start <- 0
end <- 50
label_step <- 10
line_step <- 2
x_label <- "Week"
x_start <- 0
x_end <- 8
x_step <- 1

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
need <- c("graph", "line", "x", "value")
if (!all(need %in% names(data)))
  stop("The file needs the columns ", toString(need), ".")
if (anyNA(data[need]))
  stop("A cell is empty.")
numbers <- data[c("x", "value")]
if (!all(sapply(numbers, is.numeric)))
  stop("A column of numbers holds text.")
if (min(data$value) < start || max(data$value) > end)
  stop("A value lies outside the axis.")
if (min(data$x) < x_start || max(data$x) > x_end)
  stop("A value lies outside the axis.")
if (max(rowSums(table(data$graph, data$line) > 0)) > 3)
  stop("Draw at most three lines.")
if (anyDuplicated(data[c("graph", "line", "x")]))
  stop("A line has two values at one place.")
words <- c(data$graph, data$line, y_label)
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
right <- 380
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
  dashes <- c("none", "8 5", "2 4")
  each <- unique(part$line)
  for (k in seq_along(each)) {
    one <- part[part$line == each[k], ]
    x <- left + (one$x - x_start) * x_unit
    y <- bottom - (one$value - start) * unit
    svg <- c(svg, sprintf(paste0(
      '<polyline points="%s" fill="none" ',
      'stroke="#222222" stroke-width="2.5" ',
      'stroke-dasharray="%s"/>'),
      paste(sprintf("%.2f,%.2f", x, y), collapse = " "),
      dashes[k]))
    svg <- c(svg, sprintf(paste0(
      '<circle class="dot %d" ',
      'cx="%.2f" cy="%.2f" r="4"/>'), k, x, y))
    # The white edge keeps grid lines out of the name.
    svg <- c(svg, sprintf(paste0(
      '<text class="name" stroke="white" ',
      'stroke-width="6" paint-order="stroke" ',
      'x="%.2f" y="%.2f" dy="5">',
      '%s</text>'), tail(x, 1) + 9, tail(y, 1), each[k]))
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
  names <- text[grepl('class="name"', text)]
  names <- sub(".*>(.*)</text>", "\\1", names)
  dots <- text[grepl('class="dot', text)]
  k <- as.numeric(sub('.*"dot (.)".*', "\\1", dots))
  x <- as.numeric(sub('.* cx="([^"]*)".*', "\\1", dots))
  y <- as.numeric(sub('.* cy="([^"]*)".*', "\\1", dots))
  found <- rbind(found, data.frame(
    graph = name, line = names[k],
    x = round(h[1] + (x - x1) * x_per, 2),
    value = round(v[1] + (y - y1) * per, 2)))
}
if (nrow(found) != nrow(data))
  stop("A point is missing in the picture.")
for (column in c("x", "value")) {
  gap <- max(abs(found[[column]] - data[[column]]))
  sideways <- column %in% c("x")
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
      "Line graph. The vertical axis shows ", y_label,
      ", from ", start, " to ", end, ", with a number ",
      "every ", label_step, " and a light line every ",
      line_step, ". ",
      "The horizontal axis shows ", x_label, ", from ",
      x_start, " to ", x_end, ". ",
      "Lines: ",
      toString(unique(part$line)), ".")))
}
write.csv(say, "descriptions.csv", row.names = FALSE)
cat("graphs drawn: ", nrow(say), "\n", sep = "")
cat("points drawn: ", nrow(data), "\n", sep = "")
cat("points read back: ", nrow(found), "\n", sep = "")
for (i in seq_len(nrow(found))) {
  row <- sapply(found[i, ], format, digits = 6)
  cat("point ", i, ": ", toString(row), "\n", sep = "")
}
