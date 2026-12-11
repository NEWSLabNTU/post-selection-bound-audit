# Dispatch CL897 (Fable 5.2 via the Anthropic API; executor: a Claude Code session)

Tier 1 - a consultation; if this dispatch is wrong one consultation round is lost; recovered by a new dispatch under a new file name.
Action: none
Written 2026-12-04 19:36 (UTC+08:00) by the review session "模态翻转做强". Recipient: a Claude Code session opened by the owner for this dispatch. Sending this dispatch is the owner's approval of one API call (one retry on error). [N01]

Paper sentence this serves: "the part of selection's gain beyond the best tested one-forward correction concentrates in a minority of windows with a large displacement of the Top-1 output". [N01]

## Steps

0. Compute the SHA-256 of the packet named in the claims block below [C01]; check that the receipt beside it (`CLAIMS_PACKET_CL897_DEV_READ_OR_NOT.txt`) ends in `RESULT: PASS`. Stop and report if the digest differs or the receipt is absent. [N01]
1. Make one Messages API call: model `claude-fable-5-2`; no system prompt; no tools; default temperature; `max_tokens` 64000 with streaming. Use the API key already configured on this machine; do not print it or write it to a file. [N01]
2. The single user message is the instruction paragraph below, a blank line, then the packet text unchanged from its first line to the line before its claims block (the claims block itself may be included or left out; say which in META). [N01]

Instruction paragraph (send verbatim): [N01]

```text
Please answer the six questions in section 7 of the following research packet, in order. We want your own reasoning about the mechanism and the design, and a decision, not a balanced survey. Commit to one option, one registered statistic and numeric probabilities. Where you propose a null, a control or a construction, say what it predicts that the alternatives do not. Derive what you can algebraically before recommending a statistic. If you recommend against the read, write the sentence the paper can then state. Keep added analyses within the limits the questions set. Flag any number in the packet that looks wrong or inconsistent with another.
```

3. Save the answer text verbatim, the raw response without the key, and a META file (model id, stop reason, token counts, request time, whether the claims block was sent) to the three paths in the access block. [N01]
4. If the call errors, retry once. If it ends with `stop_reason: max_tokens` and no answer text [N01], stop and report; do not rerun without the owner's approval. [N01]
5. Read no other project file, connect to no server, open no truth or sealed material. Subagents are not needed. Report the SHA-256 of the three files and stop. A refusal of your own draft by a local tool that concerns annotation alone is engineering: fix it and continue. [N01]

```access
READ   | pc | T5\cl897_dev_read_or_not_external_view\PACKET_CL897_DEV_READ_OR_NOT.md
READ   | pc | T5\cl897_dev_read_or_not_external_view\CLAIMS_PACKET_CL897_DEV_READ_OR_NOT.txt
WRITE  | pc | T5\cl897_dev_read_or_not_external_view\response_fable52\RESPONSE_CL897.md
WRITE  | pc | T5\cl897_dev_read_or_not_external_view\response_fable52\raw_response.json
WRITE  | pc | T5\cl897_dev_read_or_not_external_view\response_fable52\META.json
FORBID | 241 | *
FORBID | 142 | *
FORBID | 243 | *
FORBID | 118 | *
```

```claims
C01 | sha | T5\cl897_dev_read_or_not_external_view\PACKET_CL897_DEV_READ_OR_NOT.md | 99c3834cba5cf0e52f4e666df45617ad6eff1c0839f846461f1dfe0073498e80
N01 | nocode | instructions for one API consultation call; no statement about project code behaviour
```
