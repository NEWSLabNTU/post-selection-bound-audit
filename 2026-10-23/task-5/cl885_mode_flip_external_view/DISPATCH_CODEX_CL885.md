# Dispatch CL885 (GPT side, Codex): one independent answer to the mode-flip packet

Tier 1 - a consultation; if this dispatch is wrong one consultation round is lost; recovered by a new dispatch under a new file name.
Action: none
Written 2026-12-04 17:07 (UTC+08:00) by the review session "模态翻转做强". Recipient: a fresh Codex session opened by the owner for this dispatch. Sending this dispatch is the owner's approval of the consultation. [N01]

Paper sentence this serves: "in fixed-budget agent selection, about half of the realised gain comes from a minority of windows in which the Top-1 output jumps to another native mode", and the stronger form "the part of selection's gain beyond the best tested one-forward correction is carried by those windows". [N01]

## Step 0

Compute the SHA-256 of the packet named in the claims block below [C01] and of the receipt beside it (`CLAIMS_PACKET_CL885_MODE_FLIP_PRIMARY_AND_READINGS_v3.txt`, last line `RESULT: PASS`). Stop and report if the packet digest differs or the receipt is absent. [N01]

## Task

1. Read the packet in full. Read nothing else in the project: no other file, no server, no truth or sealed material. The packet is self-contained by design; if a fact is missing, say so under question 7 instead of looking for it. [N01]
2. Answer the seven questions of the packet's section 9, in order, in English. [N01]
3. How to answer. We want your own reasoning, not a balanced survey. Commit: one recommended primary comparison, one set of outcome regions, numeric probabilities. Where you disagree with the candidate analysis, name the step that fails and what observation would repair it. Derive what you can algebraically (identities, bounds, which statistics are mechanically related) before recommending a statistic. Do not add safeguards, robustness tests or reporting items beyond the limits the questions set; an added item must name the paper sentence it would change. If the strongest honest claim is narrower than the candidate sentence, write the narrower sentence and say what evidence would restore the wider one. [N01]
4. Write the answer to the response file named in the access block, then report its SHA-256 and stop. One answer, no follow-up work. [N01]

Subagents are allowed; a conclusion of a subagent enters the answer once you have re-derived it yourself, not before. This task runs no project code and touches no server. A refusal of your own draft by a local tool that concerns annotation alone is engineering: fix it and continue. [N01]

```access
READ   | pc | T5\cl885_mode_flip_external_view\PACKET_CL885_MODE_FLIP_PRIMARY_AND_READINGS_v3.md
READ   | pc | T5\cl885_mode_flip_external_view\CLAIMS_PACKET_CL885_MODE_FLIP_PRIMARY_AND_READINGS_v3.txt
WRITE  | pc | T5\cl885_mode_flip_external_view\response_codex\RESPONSE_CL885.md
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl885_mode_flip_external_view\PACKET_CL885_MODE_FLIP_PRIMARY_AND_READINGS_v3.md | 5d7dad74c22075566a902b4d1404f4adc2054580abb1928f83d6216e61ef2008
N01 | nocode | instructions for a consultation answer; no statement about code behaviour
```
