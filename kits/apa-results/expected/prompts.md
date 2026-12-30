# How the requests did

Each request ran five times on 2026-12-30 with claude-sonnet-5-6, each time in a new conversation, on the output of `two-means` for `study.csv`. `runs/` keeps every answer.

**`write-paragraph.md`: passed 5 of 5, after one change.** All paragraphs hold the means, standard deviations, numbers of people, the difference with its interval, Welch's test, Cohen's *d*, and the ten absent students, and every number agrees with the output. None gives a reason for the result, and none uses a word that we had ruled out.

- In the first wording, the request asked for each sentence that "says more than the output". The five answers then listed every fact that came from our own description, such as the 20 items of the test, and the list was of no use. One answer also put the mark for a missing number into the paragraph, for an interval that nobody needs. We changed the wording to "more than the output and my description together". The five runs with the first wording are kept as `write-paragraph-first-wording-1` to `-5`.
- "Only numbers that stand in the output" is a strict rule. One of the five answers with the new wording said that the .001 in *p* < .001 does not stand there, and another wrote *p* = .000023 for this reason. *p* < .001 is what APA style asks for.

**`check-section.md`: passed 5 of 5.** We gave it a poor section with five sentences that go too far: "proves", "very large", a reason that nobody measured (motivation), "nearly all of them did better", and a wrong reason for the comparison. Every answer found the first four, and every answer said that feedback was never tested apart from practice. The fifth sentence says that two groups were compared "because they were the most interesting ones", although the comparison was planned. All five questioned it, in one list or another. All also said that the section leaves out the standard deviations, the numbers of people, the absent students, the size with its interval and the third group.

Four answers gave numbers of their own to show that the groups overlap, such as "about 7 times in 10". They follow from the output if the scores are roughly normal, and we found them right. They still do not belong in a report, because no output of yours holds them.
