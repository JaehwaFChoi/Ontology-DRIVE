# 1 Settings
answers_file <- "written_answers.csv"
codes_file <- "ai_codes.csv"
codebook <- "codebook.csv"
text <- "why_hard"
main <- "first"
extra <- "second"

# 2 Read and check
answers <- read.csv(answers_file, na.strings = c("", "NA"),
                    colClasses = "character")
coded <- read.csv(codes_file, na.strings = c("", "NA"),
                  colClasses = "character")
codes <- read.csv(codebook, colClasses = "character")$code
if (!all(c("id", text) %in% names(answers)))
  stop("A column in the settings is not in the answers.")
if (!all(c("id", main) %in% names(coded)))
  stop("A column in the settings is not in the codes.")
if (!extra %in% names(coded)) coded[[extra]] <- NA
if (anyDuplicated(answers$id))
  stop("An id appears twice in the answers.")
if (anyDuplicated(coded$id))
  stop("An id appears twice in the codes.")
written <- answers[!is.na(answers[[text]]), ]
given <- coded[!is.na(coded[[main]]), ]
no_code <- sort(setdiff(written$id, given$id),
                method = "radix")
if (length(no_code) > 0)
  stop("Answers without a code: ",
       toString(head(no_code, 10)))
no_text <- sort(setdiff(given$id, written$id),
                method = "radix")
if (length(no_text) > 0)
  stop("Codes without an answer: ",
       toString(head(no_text, 10)))
used <- na.omit(c(given[[main]], given[[extra]]))
unknown <- sort(setdiff(used, codes), method = "radix")
if (length(unknown) > 0)
  stop("Not a code of the codebook: ", toString(unknown))
if (any(given[[main]] == given[[extra]], na.rm = TRUE))
  stop("An answer has the same code twice.")

# 3 Analyze
n <- nrow(given)
as_main <- table(factor(given[[main]], levels = codes))
as_extra <- table(factor(given[[extra]], levels = codes))

# 4 Report
result <- c(
  "people in the file" = nrow(answers),
  "nothing written" = nrow(answers) - nrow(written),
  "answers with a code" = n,
  "answers with two codes" = sum(!is.na(given[[extra]])))
cat(sprintf("%s: %d\n", names(result), result), sep = "")
cat(sprintf(
  "code %s: main %d, extra %d, in %.1f%% of the answers\n",
  codes, as_main, as_extra, 100 * (as_main + as_extra) / n),
  sep = "")
