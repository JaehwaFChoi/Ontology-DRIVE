# 1 Settings
items_file <- "items.csv"
picture_file <- "read_back.csv"

# 2 Read and check
items <- read.csv(items_file, colClasses = "character")
seen <- read.csv(picture_file)
need <- c("graph", "model", "stem", "A", "B", "C", "D",
          "key")
if (!all(need %in% names(items)))
  stop("The items need the columns ", toString(need), ".")
if (!all(c("graph", "label", "value") %in% names(seen)))
  stop("First draw the graphs: read_back.csv is needed.")
if (!all(items$key %in% LETTERS[1:4]))
  stop("A key is not A, B, C or D.")
if (!all(items$graph %in% seen$graph))
  stop("An item has no graph.")

# 3 Analyze
wrong_key <- not_one <- same_option <- NULL
for (i in seq_len(nrow(items))) {
  item <- items[i, ]
  pair <- seen[seen$graph == item$graph, ]
  pair <- pair[order(pair$value), ]
  low <- pair$value[1]
  high <- tail(pair$value, 1)
  options <- unlist(item[c("A", "B", "C", "D")])
  # Work out the answer again from what the picture shows.
  if (item$model == "larger") {
    right <- options == tail(pair$label, 1)
    texts <- options
  } else {
    answer <- high - low
    if (item$model == "times")
      answer <- high / low
    texts <- sapply(options, function(x) {
      parts <- as.numeric(strsplit(x, "/")[[1]])
      parts[1] / c(parts, 1)[2]
    })
    right <- abs(texts - answer) < 0.005
  }
  if (!right[match(item$key, LETTERS)])
    wrong_key <- c(wrong_key, item$graph)
  if (sum(right) != 1)
    not_one <- c(not_one, item$graph)
  if (anyDuplicated(texts))
    same_option <- c(same_option, item$graph)
}

# 4 Report
cat("items checked: ", nrow(items), "\n", sep = "")
cat("keys that are wrong: ", length(wrong_key), "\n",
    sep = "")
cat("items without exactly one right option: ",
    length(not_one), "\n", sep = "")
cat("items with two equal options: ", length(same_option),
    "\n", sep = "")
if (is.null(wrong_key)) wrong_key <- "none"
if (is.null(not_one)) not_one <- "none"
if (is.null(same_option)) same_option <- "none"
cat("look at (wrong key): ", toString(wrong_key), "\n",
    sep = "")
cat("look at (not one right option): ", toString(not_one),
    "\n", sep = "")
cat("look at (equal options): ", toString(same_option),
    "\n", sep = "")
