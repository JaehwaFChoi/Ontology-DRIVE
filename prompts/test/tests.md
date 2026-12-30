# How the requests did

Five runs each on 2026-12-30 with claude-sonnet-5-6, each in a new conversation. `runs/` keeps every answer. Five runs are one AI asked five times.

**`draft-items.md`: passed 5 of 5.** Asked for three items that draw a conclusion from a line graph. All 15 keys were right when we recomputed them, and every wrong option had a mistake. One run gave three options where it knew of no third mistake, as the request allows. Watch for two things: three runs offered an option about the point where two lines cross that a careful student could defend, and only one of them warned about it; one run wrote an item that can be guessed because its right option is the only cautious one, and said so.

**`solve-items.md`: passed 5 of 5.** The draft had one wrong key and one item with two right options. The AI saw the items without the key, and the graphs as pictures. All five solutions agreed with the numbers of the graphs and named both right options. Five more runs with the nine repaired items (`runs/solve-repaired-…`) all agreed with the key.

**`review-items.md`: passed 5 of 5.** All five runs found the five planted faults: a wrong key, two right options, a long key, a word of the stem in the key, a missing reason. They also found faults we had not planted: reasons that do not lead to their option (two of them in all five runs, a third in four) and a stem that is hard to read (in two runs).

**`plan-test.md`: not tried in five runs yet.**

Easy faults were planted on purpose. The result does not show that an AI finds subtle ones, or how people will understand an item.
