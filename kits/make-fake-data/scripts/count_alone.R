# 1 Settings
file <- "study.csv"
columns <- "method;grade;practice_minutes"

# 2 Read and check
data <- read.csv(file, colClasses = "character")
data[is.na(data) | data == ""] <- "(empty)"
names <- strsplit(columns, ";")[[1]]
for (name in names) {
  if (!(name %in% names(data))) {
    stop("There is no column named ", name,
         ". The file has: ",
         paste(names(data), collapse = ", "),
         call. = FALSE)
  }
}

# 3 Analyze
together <- do.call(paste, c(data[names], sep = " + "))
group <- as.vector(table(together)[together])
alone <- sum(group == 1)
under_5 <- sum(group < 5)

# 4 Report
cat("columns: ", paste(names, collapse = " + "),
    "\n", sep = "")
cat("people: ", nrow(data), "\n", sep = "")
cat("combinations: ", length(unique(together)),
    "\n", sep = "")
cat("smallest group: ", min(group), "\n", sep = "")
cat("people alone: ", alone, "\n", sep = "")
cat("percent alone: ",
    signif(100 * alone / nrow(data), 6), "\n", sep = "")
cat("people in groups under 5: ", under_5,
    "\n", sep = "")
