# Supplement CL893 to release CL886 · program access to every label-free input the release inventory names

Tier 2 - same launch as CL886. If this is wrong we lose a rehearsal attempt; no evaluation label is read.
Action: launch launch_a.py [C01]
Written 2026-12-04 19:10 by the coordinating session 科研（2）. Recipient and operator: CL298. Copy: session 「AutoBot WOMD读真值审查」. CL635 discipline v4, commit gate v5. [N01]

Sending condition: the owner forwarding this file is his scope decision. CL886, CL887, CL888 and CL889 stay in force otherwise [C02][C03][C04][C05]. [N01]

## Decision

1. The thirty CL308 prediction partitions named by the three seed manifests in your report [C06] may be read on 241 by the bound programs of this rehearsal, each verified against its manifest digest before use. They are model predictions under registered perturbations, sealed so that they cannot be altered before the read; reading them by program alters nothing. [N01]
2. To end the one-path-at-a-time stops: the same holds for every other input that the dev35 release inventory and its signed bindings name for stand-in mode, whatever its file name. Verify the recorded digest, read by program, and continue. Note each such input in the report. [N01]

Limits that do not move: [N01]
- program access on 241; no display of content in a terminal, a log or a report; no copy to the PC; no change to any sealed file;
- the WOMD evaluation labels and annotations are not opened, and the real provider performs no lookup;
- the two access logs and the sessions' sealed judgement folders are not opened;
- a digest mismatch stops the run.

Launch the full A now under CL888. Stop for the reasons listed in CL886 section 3 as corrected by CL887, and for nothing else. [N01]

```access
RUN    | 241 | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
READ   | 241 | /home/thsxw/cl131/cl308_womd_noise_w1/work # gate receipts and manifest-listed prediction partitions, by program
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
C05 | sha | T5\cl889_keyan2_supplement_cl308_gate_receipts\SUPPLEMENT_CL889_CL308_GATE_RECEIPTS.md | 51cc2339750398cf9d86fd1359b1bdfa49e06388aeefb957457c847e7f8dbeda
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\CL889_A_SOURCE_STAGE_COMPLETE_r2.md | 5d046e46c60042646dbed046f6750ae321c104175f59b82706f51edbe23c42d4
N01 | nocode | The coordinating session's supplement and the owner's scope decision as relayed; the description of the partitions rests on the executor's report and the registration's account of the noise waves, not on the coordinating session opening them
```
