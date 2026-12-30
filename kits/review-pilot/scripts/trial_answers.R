# 1 Settings
file <- "trial_export.csv"
test_file <- "test.csv"
person <- "code"
options <- "ABCD"

# 2 Read and check
export <- read.csv(file, colClasses = "character",
                   check.names = FALSE,
                   na.strings = character())
test <- read.csv(test_file, colClasses = "character",
                 na.strings = character())
letters4 <- strsplit(options, "")[[1]]
need <- c("item", "stem", letters4, "key")
if (!all(need %in% names(test)))
  stop("The test needs the columns ", toString(need), ".")
if (!person %in% names(export))
  stop("The export has no column with the ",
       "code of the person.")
if (any(export[[person]] == ""))
  stop("A person has no code.")
# A heading belongs to an item if it is the item's name,
# or starts with the name and a point, such as "t1. How".
column <- NULL
for (item in test$item) {
  fits <- which(names(export) == item |
                  startsWith(names(export),
                             paste0(item, ".")))
  if (length(fits) != 1)
    stop("Not exactly one column for item ", item, ".")
  column[item] <- fits
}

# 3 Analyze
# From the text that a person chose to the option's letter.
answers <- data.frame(id = trimws(export[[person]]))
unknown <- NULL
offered <- list()
for (i in seq_len(nrow(test))) {
  name <- test$item[i]
  # An item with fewer options leaves the last ones empty.
  there <- letters4[unlist(test[i, letters4]) != ""]
  offered[[name]] <- there
  texts <- trimws(unlist(test[i, there]))
  chosen <- trimws(export[[column[name]]])
  k <- match(chosen, texts)
  k[is.na(k)] <- match(chosen, there)[is.na(k)]
  letter <- there[k]
  letter[is.na(letter)] <- ""
  answers[[name]] <- letter
  lost <- sum(chosen != "" & letter == "")
  unknown <- c(unknown, rep(name, lost))
}
items <- test$item
key <- test$key
given <- as.matrix(answers[items])
blanks <- sum(given == "")
twice <- answers$id[duplicated(answers$id)]
one_letter <- answers$id[apply(given, 1, function(x)
  length(unique(x)) == 1 && x[1] != "")]
right <- colSums(t(t(given) == key))
unused <- NULL
for (q in items) for (x in offered[[q]])
  if (!any(answers[[q]] == x))
    unused <- c(unused, paste(q, x))

# 4 Report
write.csv(answers, "answers.csv", row.names = FALSE,
          quote = FALSE)
write.csv(test[c("item", "key")], "key.csv",
          row.names = FALSE, quote = FALSE)
cat("people:", nrow(answers), "\n")
cat("items:", length(items), "\n")
cat("answers left blank:", blanks - length(unknown), "\n")
cat("answers that are not an option:", length(unknown),
    "\n")
cat("people who stand in the file twice:", length(twice),
    "\n")
cat("people with one letter everywhere:",
    length(one_letter), "\n")
cat("options nobody chose:", length(unused), "\n")
for (q in items)
  cat("right answers ", q, ": ", right[[q]], "\n",
      sep = "")
look <- list("not an option" = unknown, "twice" = twice,
             "one letter everywhere" = one_letter,
             "nobody chose" = unused)
for (name in names(look)) {
  x <- toString(unique(look[[name]]))
  if (x == "") x <- "none"
  cat("look at (", name, "): ", x, "\n", sep = "")
}
