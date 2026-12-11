# Dispatch: Codex review of the CL250 draft (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing one draft task brief for logical defects before it is sent to an executor. Read these files, in this order, and nothing else:

1. `D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\PROMPT_CL250_womd_eval_ledger_forward_DRAFT_v0_1.md` (the draft under review; SHA-256 885c281edad4efe0679774931c2ead834cf8a25b467928450650fff5c3d012f7 — check it first and stop if it differs)
2. `D:\Codex\2026-10-23\task-5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md`
3. `D:\Codex\2026-10-23\task-5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md`, `…_ADDENDUM_02.md`, `…_ADDENDUM_03.md`
4. `D:\Codex\2026-10-23\task-5\cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md` and `PROMPT_CL197_SUPPLEMENT_01.md` to `…_04.md`
5. `D:\Codex\2026-10-23\task-5\cl242_womd_status_read\REPORT_CL242.md` (state of the training runs and the scheduler)

Context in three sentences. A frozen registration says that no evaluation window's future ground truth may be read until all three training seeds have finished; two seeds finish tonight, the third is still training. The draft asks an executor to build evaluation inputs and run the model's forward passes for the two finished seeds now, storing outputs, with no scoring. Your job is to find places where following the draft literally would (a) use or expose future ground truth, (b) depart from the frozen registration or its addenda, (c) interfere with the running training jobs or the scheduler that will launch the third seed, (d) leave the executor with an ambiguity it would have to guess at, or (e) produce a ledger that the registered analyses in section 4 of the registration could not later be computed from.

Rules:
- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(e). For each: quote the draft's sentence, state the concrete failure it leads to, and give the replacement wording. One defect per item.
- Mark each item MUST-FIX (the failure would actually occur, or the registration is contradicted) or OPTIONAL (clearer, but nothing breaks). If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra tests, extra reports, extra logging, or process steps that prevent no failure of types (a)–(e). Do not restate what the draft already does correctly. Do not comment on style.
- If a part of the draft is correct, say nothing about it. If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict: sendable as is / sendable after MUST-FIX items / not sendable", and nothing after it.
- Answer in Chinese. At most about 900 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\REVIEW_CODEX_CL250.md` and also print it in your reply.
