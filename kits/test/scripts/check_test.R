# 1 Settings
file <- "test_draft.csv"
plan_file <- "test_plan.csv"
options <- "ABCD"
longer <- 1.5

# 2 Read and check
draft <- read.csv(file, colClasses = "character",
                  na.strings = character())
plan <- read.csv(plan_file)
letters4 <- strsplit(options, "")[[1]]
whys <- paste0(letters4, "_why")
need <- c("item", "content", "level", "stem", letters4,
          "key", whys, "solved")
if (!all(need %in% names(draft)))
  stop("The draft needs the columns ", toString(need), ".")
if (!all(c("content", "level", "items") %in% names(plan)))
  stop("The plan needs the columns ",
       "content, level and items.")
if (anyDuplicated(draft$item))
  stop("An item name appears twice.")
if (!all(draft$key %in% letters4))
  stop("A key is not one of the options.")
# An item with fewer options leaves the last ones empty.
if (any(draft[c("stem", letters4[1:2])] == ""))
  stop("A stem, option A or option B is empty.")
for (i in seq_len(nrow(draft)))
  if (draft[i, draft$key[i]] == "")
    stop("A key names an empty option.")
marks <- unlist(strsplit(draft$solved, ""))
if (!all(marks %in% letters4))
  stop("The column solved may hold only option letters.")

# 3 Analyze
# How many items does each cell of the plan have?
cells <- paste(plan$content, plan$level, sep = ", ")
mine <- paste(draft$content, draft$level, sep = ", ")
gap <- sapply(cells, function(x) sum(mine == x)) -
  plan$items
outside <- sum(!mine %in% cells)
signs <- c("the second solution contradicts the key",
           "more than one right option",
           "two equal options",
           "a wrong option without a reason",
           "the key is by far the longest option",
           "a word of the stem stands only in the key")
found <- matrix(FALSE, nrow(draft), length(signs))
for (i in seq_len(nrow(draft))) {
  one <- unlist(draft[i, ])
  key <- one[["key"]]
  solved <- strsplit(one[["solved"]], "")[[1]]
  there <- letters4[one[letters4] != ""]
  wrong <- setdiff(there, key)
  texts <- tolower(trimws(gsub("\\s+", " ", one[there])))
  longest <- max(nchar(one[wrong]))
  # Words of five letters or more, in small letters.
  words <- lapply(tolower(one), function(x)
    regmatches(x, gregexpr("[a-z]{5,}", x))[[1]])
  clue <- setdiff(intersect(words$stem, words[[key]]),
                  unlist(words[wrong]))
  found[i, ] <- c(
    length(solved) > 0 && !key %in% solved,
    length(solved) > 1,
    anyDuplicated(texts) > 0,
    any(one[paste0(wrong, "_why")] == ""),
    nchar(one[[key]]) >= longer * longest,
    length(clue) > 0)
}

# 4 Report
cat("items:", nrow(draft), "\n")
cat("cells of the plan:", nrow(plan), "\n")
cat("items missing from the plan's cells:",
    -sum(gap[gap < 0]), "\n")
cat("items too many in the plan's cells:",
    sum(gap[gap > 0]), "\n")
cat("items outside the plan:", outside, "\n")
for (letter in letters4)
  cat("key at ", letter, ": ",
      sum(draft$key == letter), "\n", sep = "")
cat("items solved a second time:",
    sum(draft$solved != ""), "\n")
for (j in seq_along(signs))
  cat(signs[j], ": ", sum(found[, j]), "\n", sep = "")
for (j in seq_along(signs)) {
  look <- toString(draft$item[found[, j]])
  if (look == "") look <- "none"
  cat("look at (", signs[j], "): ", look, "\n", sep = "")
}
for (j in which(gap != 0))
  cat("cell ", cells[j], ": ", sprintf("%+d", gap[j]),
      "\n", sep = "")
