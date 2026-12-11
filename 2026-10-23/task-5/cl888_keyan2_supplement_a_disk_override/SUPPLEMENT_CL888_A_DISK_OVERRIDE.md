# Supplement CL888 to release CL886 · run rehearsal A now with a rehearsal-scoped disk override

Tier 2 - same launch as CL886. If this is wrong we lose a rehearsal attempt; no label is read. The formal read is not covered.
Action: launch launch_a.py [C01]
Written 2026-12-04 18:30 by the coordinating session 科研（2）. Recipient and operator: CL298. Copy: session 「AutoBot WOMD读真值审查」. CL635 discipline v4, commit gate v5. [N01]

Sending condition: the owner forwarding this file is his authorization (his words at 18:29: time is tight, start now). CL886 and CL887 stay in force except for the disk rule replaced below [C02][C03]. [N01]

## Facts

The snapshot found 63.06 GB free on /mnt/evo against a 70 GB floor [C04]. The floor is also a constant inside the reader: every seed and joint process stops at start when /mnt/evo has less than that free, wherever the run root is [C05][C06]. Lowering the release's number alone would move the stop into the reader's first process. [N01]

## What is authorized for rehearsal A, and for nothing else

1. Run A now with that one capacity constant lowered for the rehearsal processes to 20 GB. Do it outside the candidate: the dev35 archive, its deployed members and both frozen kernels keep their recorded bytes [C07]. How you inject the value (wrapper, start-up hook, launcher change) is your engineering; record the mechanism and the diff. Adjust launcher admission checks that the mechanism trips, under CL886 section 2 item 4. [N01]
2. Disk rule for this run, replacing the 70 GB line of CL886 section 2 item 2: start when /mnt/evo has at least 40 GB free; keep everything A writes under 10 GB in total; stop the run and report if free space on /mnt/evo falls below 30 GB at any phase start. These are the coordinating session's margins to protect the trainings that write to the same disk, not registered thresholds. [N01]
3. Everything else as released: stand-in mode, no label, serial phases, amendment r5 acceptance rows, dev34 same-input comparison, the core's end-of-run memory reading. [N01]

## What the report must say

State that the reader's own 70 GB start check was not exercised at its registered value in this rehearsal, give the value used and the mechanism, and report the bytes A actually wrote and the free space before and after. [N01]

## Not covered

The formal read uses the unmodified reader and will refuse to start while /mnt/evo has less than 70 GB free. Freeing space or amending that check is a separate owner decision, handled in parallel. [N01]

```access
RUN    | 241 | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1 # launch_a.py names this root once, to confirm the interpreter with samefile; no write under it
WRITE  | 241 | /mnt/evo/thsxw/cl436_a_dev35*
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A
READ   | pc | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md
READ   | pc | T5\cl887_keyan2_supplement_provider_boundary\SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
```

```claims
C01 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736
C02 | sha | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee
C03 | sha | T5\cl887_keyan2_supplement_provider_boundary\SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md | 600b48a93bf8427b413a9c10ac8834cc5c3439ba09193b9a123abe95d95649ba
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\STOP_CL887_A_241_DISK_FLOOR.md | 3d6f5c8977e57670195d0f45e60cfe51984b47b63f3891b9a8add8040ccbe56e
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | 19 | contains "EVO, EVO_RESERVE = '/mnt/evo', 70 * 10 ** 9"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\environment.py | 98 | contains "free space on /mnt/evo below 70 GB"
C07 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
N01 | nocode | The coordinating session's supplement, the owner's authorization as relayed and the margins for this run; code assertions carry their own C claims
```
