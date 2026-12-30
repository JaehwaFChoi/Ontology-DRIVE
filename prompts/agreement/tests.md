# What the prompts gave

Tried on 2026-12-30 with claude-sonnet-5-6: five new conversations for each prompt, none left out. The AI saw only the request and the files. The codes are those of two simulated coders.

| Prompt | What came back |
|---|---|
| `ask-why` | All five recommended Cohen's kappa without weights, together with the percentage of agreement, the table of both codes and the agreement for each code. |
| `run-entry` | All five ran the script and showed every printed line unchanged. All five noticed that the file was the example and not real coding. |
| `explain-code` | All five explained the lines correctly and proposed a change to one code. We ran the changes: every predicted value was right. |
| `compare-interpretations` | We gave them an interpretation with four planted mistakes. All five found all four and added that two coders can agree and both be wrong. |

Expect other words from another AI or on another day. Check numbers against the printed output.
