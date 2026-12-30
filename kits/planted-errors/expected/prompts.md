# How the request did

`find-errors.md` ran five times on 2026-12-30 with claude-sonnet-5-6 on `planted.csv`, made from `study.csv` with the settings in the script. The AI could run Python and got a description of the columns, but not the key. `runs/` keeps every answer.

| Mistake | Found in |
|---|---|
| a group name without its last letter | 5 of 5 |
| a score above the highest score | 5 of 5 |
| 999 typed over a score | 5 of 5 |
| a word after the score | 5 of 5 |
| the whole row twice | 5 of 5 |
| 0 typed for an empty cell | 5 of 5 |
| another possible score | 4 of 5, because the column `passed` contradicts it |
| another group | 5 of 5 saw that the groups have 81 and 79 students instead of 80; nobody can say from this file who was moved, and none claimed to |

**One answer was wrong.** The fourth run missed the changed score: posttest 7 beside `passed` = yes. And it wrote that `passed` agrees with the posttest apart from three other lines, which is not true. A sentence that says "I checked this" is not a check.

None of the five changed the file or guessed a right value, and all said which kinds of mistakes they could not have found.

**An earlier trial.** `runs/find-errors-trial.md` used the first version of the script, which left the rows sorted by group. The AI then found the moved student too, because the row stood in the wrong block. The script now sorts by the first column, so that the place in the file gives nothing away.
