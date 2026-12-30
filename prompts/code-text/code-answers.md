I am giving you two files:

- codebook.csv: the codes, what each means, when to use it and when not;
- [answers file]: one answer on each line, with an id. The question was: "[question]".

Give every answer a code. Rules:

- Read each answer yourself and decide from its meaning. Do not sort the answers with a program that looks for words.
- Use only the codes in codebook.csv, spelled as they are there.
- `first` is the main reason in the answer. Fill in `second` only if the answer clearly names two reasons. Otherwise leave it empty.
- Do not change, shorten or correct an answer. Do not leave one out.

Write the result to a file [codes file] with the columns id, first, second: one line for each answer, in the order of the answers file.

Then list the ids of the answers you were least sure about, each with the code you nearly chose. Do not give me counts or percentages; I will compute them with code.
