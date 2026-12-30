# 1 Settings
model <- "difference"
heights <- "heights.csv"
places <- "places.csv"
label_step <- 10
line_step <- 2
min_gap <- 4
axis_top <- 50

# 2 Read and check
values <- read.csv(heights)
words <- read.csv(places)
if (!model %in% c("larger", "difference", "times"))
  stop("model must be larger, difference or times.")
if (!"height" %in% names(values))
  stop("The heights need the column height.")
if (!is.integer(values$height))
  stop("The heights must be whole numbers.")
if (min(values$height) <= 0)
  stop("A height must be above 0.")
if (max(values$height) > axis_top)
  stop("A height is above the axis.")
if (anyDuplicated(values$height))
  stop("A height is in the list twice.")
if (!all(c("place", "thing") %in% names(words)))
  stop("The places need the columns place and thing.")

# 3 Analyze
days <- c("Tuesday", "Friday")
# Each order puts the right option (0) and the three
# mistakes (1, 2, 3) at A to D. Over all twelve, each
# stands equally often at each letter.
orders <- c("0123", "1032", "2301", "3210", "2013", "0231",
            "1320", "3102", "0312", "3021", "1203", "2130")
reasons <- c("the bars are equal",
             "a bar ends between two lines",
             "the bars look almost alike",
             "not a whole number of times",
             "an option is a long decimal",
             "two ways lead to one number",
             "fewer than three believable mistakes")
sorted <- sort(values$height)
pairs <- expand.grid(high = sorted, low = sorted)
pairs <- pairs[pairs$low <= pairs$high, ]
items <- bars <- left_out <- ranks <- NULL
for (row in seq_len(nrow(pairs))) {
  low <- pairs$low[row]
  high <- pairs$high[row]
  k <- NROW(items)
  # After every twelve items the days change places.
  first <- (k + k %/% 12) %% 2
  top <- days[first + 1]
  other <- days[2 - first]
  # The right answer first, then a rule for each mistake.
  if (model == "larger") {
    mistakes <- c("wrong-bar", "same", "looks-only")
    numbers <- ways <- 0:3
    options <- c(top, other, "The same on both days",
                 "The graph does not show it")
    ask <- "On which day were there more THING?"
  }
  if (model == "difference") {
    rules <- c("key", "scale-step", "adds",
               "reads-one-bar", "reads-lower-bar")
    gap <- high - low
    numbers <- c(gap, gap / line_step, high + low, high,
                 low)
    ways <- numbers
    # Nobody believes an option that is above the axis
    # or smaller than a tenth of the right answer.
    use <- which(gap / 10 <= numbers & numbers <= axis_top)
    use <- setdiff(use, 1)
    # With all four left, one must go: in every second
    # group of four items another one. Then the right
    # answer is not always the second smallest option.
    if (length(use) == 4 && k %/% 4 %% 2 == 0)
      use <- setdiff(use, 5)
    if (length(use) == 4)
      use <- setdiff(use, if (low > gap) 2 else 3)
    mistakes <- rules[use]
    numbers <- c(gap, ways[use])
    options <- sprintf("%g", numbers)
    ask <- paste0("How many more THING were there on ",
                  top, " than on ", other, "?")
  }
  if (model == "times") {
    mistakes <- c("subtracts", "upside-down", "line-as-one")
    # what someone reads who counts each light line as 1
    a <- high - high %% label_step
    a <- a + (high %% label_step) / line_step
    b <- low - low %% label_step
    b <- b + (low %% label_step) / line_step
    numbers <- c(high / low, high - low, low / high, a / b)
    ways <- numbers
    options <- sprintf("%g", numbers)
    options[3] <- sprintf("1/%g", high / low)
    ask <- paste0("How many times as many THING were ",
                  "there on ", top, " as on ", other, "?")
  }
  long <- abs(numbers * 10 - round(numbers * 10)) > 1e-9 &
    !startsWith(options, "1/")
  # Combinations that must not become an item.
  bad <- c(low == high,
           low %% line_step > 0 || high %% line_step > 0,
           high - low < min_gap,
           model == "times" && high %% low > 0,
           any(long),
           anyDuplicated(ways) > 0,
           length(numbers) < 4)
  if (any(bad)) {
    left_out <- rbind(left_out, data.frame(
      low, high, reason = reasons[which(bad)[1]]))
    next
  }
  place <- words[k %% nrow(words) + 1, ]
  name <- sprintf("item%02d", k + 1)
  stem <- paste0(
    "The graph shows the number of THING at a ",
    place$place, " on two days. ", ask)
  stem <- gsub("THING", place$thing, stem)
  order <- strsplit(orders[k %% 12 + 1], "")[[1]]
  order <- as.numeric(order) + 1
  from <- c("key", mistakes)[order]
  options <- options[order]
  items <- rbind(items, data.frame(
    graph = name, model, stem,
    A = options[1], B = options[2],
    C = options[3], D = options[4],
    key = LETTERS[which(order == 1)],
    A_from = from[1], B_from = from[2],
    C_from = from[3], D_from = from[4]))
  ranks <- c(ranks, rank(numbers)[1])
  bars <- rbind(bars, data.frame(
    graph = name, label = days,
    value = if (first == 0) c(high, low) else c(low, high)))
}
if (is.null(items))
  stop("No combination can be used.")

# 4 Report
write.csv(items, "items.csv", row.names = FALSE)
write.csv(bars, "bars.csv", row.names = FALSE)
write.csv(left_out, "left_out.csv", row.names = FALSE)
cat("pairs of heights: ", nrow(pairs), "\n", sep = "")
for (reason in reasons)
  cat("left out, ", reason, ": ",
      sum(left_out$reason == reason), "\n", sep = "")
cat("items written: ", nrow(items), "\n", sep = "")
for (letter in LETTERS[1:4])
  cat("key at ", letter, ": ", sum(items$key == letter),
      "\n", sep = "")
sizes <- c("smallest", "second smallest",
           "second largest", "largest")
if (model != "larger")
  for (i in 1:4)
    cat("key is the ", sizes[i], " option: ",
        sum(ranks == i), "\n", sep = "")
cat(sprintf("%s, key %s: %s | %s | %s | %s\n",
            items$graph, items$key, items$A, items$B,
            items$C, items$D), sep = "")
