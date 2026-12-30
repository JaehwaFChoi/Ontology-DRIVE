# 1 Settings
file <- "bars.csv"
y_label <- "Visitors"
start <- 0
end <- 50
label_step <- 10
line_step <- 2

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
need <- c("graph", "label", "value")
if (!all(need %in% names(data)))
  stop("The file needs the columns ", toString(need), ".")
if (anyNA(data[need]))
  stop("A cell is empty.")
numbers <- data[c("value")]
if (!all(sapply(numbers, is.numeric)))
  stop("A column of numbers holds text.")
if (min(data$value) < start || max(data$value) > end)
  stop("A value lies outside the axis.")
if (anyDuplicated(data[c("graph", "label")]))
  stop("A bar appears twice in one graph.")
words <- c(data$graph, data$label, y_label)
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
  wide <- (right - left) / nrow(part)
  for (i in seq_len(nrow(part))) {
    x <- left + (i - 0.8) * wide
    y <- bottom - (part$value[i] - start) * unit
    svg <- c(svg, sprintf(paste0(
      '<rect class="bar" x="%.2f" y="%.2f" width="%.2f" ',
      'height="%.2f" fill="#4a7ba6"/>'),
      x, y, 0.6 * wide, bottom - y))
    svg <- c(svg, sprintf(paste0(
      '<text class="name" x="%.2f" y="272" ',
      'text-anchor="middle">%s</text>'),
      x + 0.3 * wide, part$label[i]))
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
  names <- text[grepl('class="name"', text)]
  bars <- text[grepl('class="bar"', text)]
  y <- as.numeric(sub('.* y="([^"]*)".*', "\\1", bars))
  found <- rbind(found, data.frame(
    graph = name,
    label = sub(".*>(.*)</text>", "\\1", names),
    value = round(v[1] + (y - y1) * per, 2)))
}
if (nrow(found) != nrow(data))
  stop("A bar is missing in the picture.")
for (column in c("value")) {
  gap <- max(abs(found[[column]] - data[[column]]))
  if (gap > line_step / 10)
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
      "Bar graph. The vertical axis shows ", y_label,
      ", from ", start, " to ", end, ", with a number ",
      "every ", label_step, " and a light line every ",
      line_step, ". ",
      "Bars from left to right: ",
      toString(part$label), ".")))
}
write.csv(say, "descriptions.csv", row.names = FALSE)
cat("graphs drawn: ", nrow(say), "\n", sep = "")
cat("bars drawn: ", nrow(data), "\n", sep = "")
cat("bars read back: ", nrow(found), "\n", sep = "")
for (i in seq_len(nrow(found))) {
  row <- sapply(found[i, ], format, digits = 6)
  cat("bar ", i, ": ", toString(row), "\n", sep = "")
}
