# 1 Settings
file <- "boxes.csv"
y_label <- "Minutes"
start <- 0
end <- 50
label_step <- 10
line_step <- 2

# 2 Read and check
data <- read.csv(file, na.strings = c("", "NA"))
need <- c("graph", "group", "min", "q1",
          "median", "q3", "max")
if (!all(need %in% names(data)))
  stop("The file needs the columns ", toString(need), ".")
if (anyNA(data[need]))
  stop("A cell is empty.")
if (!all(sapply(data[need[3:7]], is.numeric)))
  stop("A column of numbers holds text.")
if (min(data$min) < start || max(data$max) > end)
  stop("A value lies outside the axis.")
five <- as.matrix(data[need[3:7]])
if (any(five[, -1] < five[, -5]))
  stop("The five numbers are out of order.")
if (anyDuplicated(data[c("graph", "group")]))
  stop("A group appears twice in one graph.")
words <- c(data$graph, data$group, y_label)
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
  bar <- paste0('<line x1="%.2f" y1="%.2f" x2="%.2f" ',
                'y2="%.2f" stroke="#222222" ',
                'stroke-width="2"/>')
  for (i in seq_len(nrow(part))) {
    x <- left + (i - 0.5) * wide
    five <- unlist(part[i, c("min", "q1", "median", "q3",
                             "max")])
    y <- bottom - (five - start) * unit
    svg <- c(svg, sprintf(
      bar, x, y[c(1, 4)], x, y[c(2, 5)]))
    svg <- c(svg, sprintf(paste0(
      '<rect x="%.2f" y="%.2f" width="80" height="%.2f" ',
      'fill="#a9c3da"/>'), x - 40, y[4], y[2] - y[4]))
    svg <- c(svg, sub("<line", '<line class="mark"',
                      sprintf(bar, x - 40, y, x + 40, y)))
    svg <- c(svg, sprintf(bar, x + c(-40, 40), y[2],
                          x + c(-40, 40), y[4]))
    svg <- c(svg, sprintf(paste0(
      '<text class="name" x="%.2f" y="272" ',
      'text-anchor="middle">%s</text>'), x, part$group[i]))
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
  marks <- text[grepl('class="mark"', text)]
  y <- as.numeric(sub('.* y1="([^"]*)".*', "\\1", marks))
  five <- matrix(round(v[1] + (y - y1) * per, 2),
                 ncol = 5, byrow = TRUE)
  colnames(five) <- c("min", "q1", "median", "q3", "max")
  found <- rbind(found, data.frame(
    graph = name,
    group = sub(".*>(.*)</text>", "\\1", names),
    five))
}
if (nrow(found) != nrow(data))
  stop("A box is missing in the picture.")
for (column in need[3:7]) {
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
      "Box plot. The vertical axis shows ", y_label,
      ", from ", start, " to ", end, ", with a number ",
      "every ", label_step, " and a light line every ",
      line_step, ". ",
      "Boxes from left to right: ",
      toString(part$group), ".")))
}
write.csv(say, "descriptions.csv", row.names = FALSE)
cat("graphs drawn: ", nrow(say), "\n", sep = "")
cat("boxes drawn: ", nrow(data), "\n", sep = "")
cat("boxes read back: ", nrow(found), "\n", sep = "")
for (i in seq_len(nrow(found))) {
  row <- sapply(found[i, ], format, digits = 6)
  cat("box ", i, ": ", toString(row), "\n", sep = "")
}
