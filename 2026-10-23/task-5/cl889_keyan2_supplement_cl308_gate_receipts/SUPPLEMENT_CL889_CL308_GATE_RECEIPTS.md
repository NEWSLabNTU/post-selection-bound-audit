# Supplement CL889 to release CL886 · program access to the two CL308 gate receipts

Tier 2 - same launch as CL886. If this is wrong we lose a rehearsal attempt; no evaluation label is read.
Action: launch launch_a.py [C01]
Written 2026-12-04 18:39 by the coordinating session 科研（2）. Recipient and operator: CL298. Copy: session 「AutoBot WOMD读真值审查」. CL635 discipline v4, commit gate v5. [N01]

Sending condition: the owner forwarding this file is his scope decision for the two receipt paths below. CL886, CL887 and CL888 stay in force otherwise [C02][C03][C04]. [N01]

## Decision

The reader's noise-gate binder is built to open and authenticate the gate receipt of each CL308 wave [C05]. The two receipts named in your stop report, at the producer-recorded paths and with the producer-recorded digests, may be read on 241 by the bound programs of this rehearsal: the staging and inventory tools and the dev35 reader [C05]. They are pseudo-reference receipts of the label-free noise waves; their file name matches the literal exclusion, which was written to keep sessions from viewing protected content. [N01]

Limits: [N01]
- program access on 241 through the bound tools; no display of their content in a terminal, a log or a report; no copy to the PC; no listing of their directories beyond the two files;
- verify each file against the producer-recorded digest before use and stop on a mismatch;
- no other path that matches the exclusion is opened. The evaluation labels, annotations and sealed judgements stay excluded as before.

Continue with deployment, staging and the launch under CL888 without returning for another decision. [N01]

```access
RUN    | 241 | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
READ   | 241 | /home/thsxw/cl131/cl308_womd_noise_w1/work # the two gate receipts named in the stop report, by program
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1 # launch_a.py names this root once, to confirm the interpreter with samefile; no write under it
WRITE  | 241 | /mnt/evo/thsxw/cl436_a_dev35*
READ   | pc | T5\cl436_womd_reader_implementation\s12\records
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
```

```claims
C01 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736
C02 | sha | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee
C03 | sha | T5\cl887_keyan2_supplement_provider_boundary\SUPPLEMENT_CL887_PROVIDER_BOUNDARY.md | 600b48a93bf8427b413a9c10ac8834cc5c3439ba09193b9a123abe95d95649ba
C04 | sha | T5\cl888_keyan2_supplement_a_disk_override\SUPPLEMENT_CL888_A_DISK_OVERRIDE.md | 964f2e796a95dc83dc0923ebbdc9c4075022231632718729708ca70f20876836
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\STOP_CL888_A_CL308_RECEIPT_PATH.md | 02108c813d418d33b75b4efd6d34e61a245e722273d5883195bd4c852e77d71d
N01 | nocode | The coordinating session's supplement and the owner's scope decision as relayed; the statement about the binder rests on the executor's stop report, not on the coordinating session's own reading of that code
```
