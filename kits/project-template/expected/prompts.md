# How the request did

`repeat-project.md` ran five times on 2026-12-30 with claude-sonnet-5-6 on the folder `example/`, with `study.csv` in `data/clean/`, each time in a new conversation. The AI could run Python, not R. `runs/` keeps every answer.

We had planted three gaps: the script in the folder compares another group than the stored output does; one mean in the report has two digits swapped (11.62 for 11.26); and the report names a difference some weeks later that no code calculates (1.9).

**Passed 5 of 5.** Every answer found all three, gave the stored and the new value of all 17 lines that differ, and said that with the group `feedback` the script prints the stored output exactly. Every answer kept this trial apart from the repeat and changed no file. All also calculated the later difference: it is 3.01 points, not 1.9. We checked this number.

**What we had not planted.** All five got stuck at the first step: the README said "Run `code/two_means.py`", and the script did not find the data, which are in another folder. All noticed that the versions of the programs are missing, that there is no R script although the record mentions R, and that nothing explains the three group names. The forms of this entry now ask for the exact commands, the folder in the setting `file`, and a line in the codebook for every group. This is why it is worth letting a stranger try.
