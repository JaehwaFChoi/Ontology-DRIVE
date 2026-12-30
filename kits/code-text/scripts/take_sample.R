# 1 Settings
answers_file <- "written_answers.csv"
text <- "why_hard"
start <- 3
step <- 5
sample_file <- "sample.csv"

# 2 Read and check
answers <- read.csv(answers_file, na.strings = c("", "NA"),
                    colClasses = "character")
if (!all(c("id", text) %in% names(answers)))
  stop("A column in the settings is not in the file.")
if (anyDuplicated(answers$id))
  stop("An id appears twice.")
if (start < 1 || start > step)
  stop("start must be from 1 to step.")

# 3 Analyze
written <- answers[!is.na(answers[[text]]), ]
written <- written[order(written$id, method = "radix"), ]
if (nrow(written) < start + step)
  stop("The sample has fewer than 2 answers.")
sample <- written[seq(start, nrow(written), by = step), ]

# 4 Report
write.csv(sample[, c("id", text)], sample_file,
          row.names = FALSE)
cat("answers written: ", nrow(written), "\n", sep = "")
cat("answers in the sample: ", nrow(sample), "\n", sep = "")
cat("first in the sample: ", sample$id[1], "\n", sep = "")
cat("last in the sample: ", sample$id[nrow(sample)], "\n",
    sep = "")
