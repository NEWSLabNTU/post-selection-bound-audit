# Release CL886 (second file) · rehearsal A of dev35 on 241, one authorization for the whole sequence

Tier 2 - a detached CPU job on a shared host. If this is wrong we lose a rehearsal attempt and some hours; recovered by a fresh attempt directory. No label is read, so nothing unrecoverable is spent.
Action: launch launch_a.py [C01]
Written 2026-12-04 18:12 by the coordinating session 科研（2）. Recipient and operator: CL298. Copy: session 「AutoBot WOMD读真值审查」. CL635 discipline v4, research-core current release, commit gate v5. [N01]

Sending condition: the owner forwarding this file to CL298 is his authorization to connect to 241 and to carry out everything in section 2, in one go. The formal WOMD access is not authorized here and keeps its own decision. [N01]

Inputs: the accepted dev35 archive [C02], the executable release material and its tools [C03][C04][C05], the signed amendment r5 [C06], the label-free inputs named in section 3 of that material. Writes: one task root on 241. Downstream: the reviewer session gates the A result once; then the formal-access decision. Spend: CPU and RAM on 241 for the three serial seed phases and the joint phase; no GPU. [N01]

## 1 Why this release replaces the staged approvals

The owner's ruling of 2026-12-04 18:09: engineering has to be just good enough for the experiment to run; no more rounds of local repair, and tests belong on the server. A reads no label and can be repeated, so its failures cost minutes. The delivered material plans separate approvals for observation, source staging, release assembly and launch, each returning to a reviewer and to the owner [C03]. Under this release those approvals are issued by the operator himself inside the bounds below, and nobody is asked between stages. [N01]

What the coordinating session read: the launcher in full [C01]; sections 1 to 4 of the release material [C03]; the lines of the observer that decide pass or hold [C07]. Not read: prepare_a.py, the comparator, the checkers, the r3 controller. Statements below about those files are properties to keep, not descriptions of their code. [N01]

## 2 What to do, in order, without waiting for anyone

1. Connect by the logged route; first command nvidia-smi. Take the read-only snapshot of section 2 of the material: host, time, available RAM, swap state, free space on the task filesystem, interpreter identity [C03]. [N01]
2. Resource rule for this rehearsal (the coordinating session's engineering margin, not a registered threshold): proceed when no swap device is active, available RAM is at least 24 GiB, and free space on the task filesystem stays at or above 70 GB after the staged bytes. The reader itself refuses an active swap device [C08] and the core stops at its own 12 GiB resident-memory limit; 24 GiB leaves the same amount again for the trainings already on the host. Occupancy and reservations of the CL417 second pair and of MTR WOMD that you cannot source are recorded as unknown and do not hold the run; the observer as delivered would hold on them [C07]. If the rule fails, stop and report the numbers. [N01]
3. Deploy, stage the label-free sources, assemble the release and launch the serial controller as the material describes [C03], with nice 19, lowest I/O class, GPU excluded. Sign the source, release and launch bindings yourself. Use a fresh attempt directory for each attempt and keep every earlier attempt untouched. [N01]
4. Engineering failures are yours to fix inside this release: a path, an environment detail, a launcher or checker admission condition that concerns site forms, approvals or attempt directories, a tool of your own that misreads a correct output. Issue the changed tool under a new file name, record the diff and the reason, rerun, and report afterwards. Do not send these to a reviewer first. [N01]
5. When the controller ends, return one report: per phase the exit state; the core's end-of-run resident-memory reading on a passing seed; the result of each amendment r5 acceptance row; the dev34 same-input comparison; which branches the run did not exercise. [C06]

## 3 What you may not change, and when to stop

Stop and report, without repairing, if any of these happens: [N01]
- the candidate bytes differ from the accepted archive [C02], or either frozen kernel differs from its recorded digest [C06];
- the run would construct the real provider, open a label, an annotation or a protected path, or leave stand-in mode;
- an amendment r5 acceptance row fails, or an existing output differs from dev34 on the same input. Report the observed and required values; never edit a check until it passes;
- the core's end check is exceeded or its reading is unavailable;
- the resource rule of step 2 fails, or another user's process would have to be touched.

Inputs stay the label-free ones the material names; nothing else under the WOMD evaluation tree is read or listed. No evaluation shard leaves 241. No sudo. A dropped connection is not a failure of the detached controller: inspect its PID and receipts on reconnect. If you do not understand a requirement here, stop and ask instead of guessing. [N01]

## 4 Roles after this release

The reviewer session does not review tools or bindings before the run. It gates the A report once, against the amendment r5 acceptance rows and the stop list above. The coordinating session then brings the formal-access decision to the owner with the two pre-launch files. [N01]

```access
RUN    | 241 | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1 # launch_a.py names this root once, to confirm the interpreter with samefile; no write under it
WRITE  | 241 | /mnt/evo/thsxw/cl436_a_dev35*
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
```

```claims
C01 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736
C02 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\A_EXECUTABLE_RELEASE_DEV35_r2.md | 4fec7a3c93f30726cf2f08ee8da0846e0990913922804f02148b599f794d6752
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\TOOLS_SHA256SUMS_r3.txt | da9a72251ffabdbdf80e587586b577846533ae1230ab21d29adf9f7dbe843989
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\A_COMPARATOR_PATH_CORRECTION_r3b.md | c04b11a3ed8286c1dcf7f7ab27264773f92cfed508cef5fd8a79f1f594c217bb
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\cl879_merged_amendment\SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\observe_241.py | 90 | contains "'pass' if enough else 'hold'"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl875_a_prep\candidate\dev34\womdr\environment.py | 65 | contains "active swap device"
N01 | nocode | The coordinating session's release, its scope, the owner's ruling as relayed, and properties to keep; code assertions carry their own C claims
```
