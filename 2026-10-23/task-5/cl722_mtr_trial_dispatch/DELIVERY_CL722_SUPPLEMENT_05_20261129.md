# CL722 Supplement 05. Synthetic test cleanup and 241 GPU 1 process identification

Tier 1 - an incorrect inventory could misidentify a training process or misstate the disposition of the approved cleanup. The claims receipt and the raw observations allow the checks to be repeated.
Action: none

## 0. Authority and state

The Supplement 05 dispatch SHA-256 matched its adjoining PASS receipt. The 22:51 owner ruling approved the stated two-target cleanup. The dispatch preserves the `/home` task directory because it holds the pending 241 training-speed inputs and tools. Its C01 claim names `trial_data.py`, the dataset reader. The review discipline requires an executable with a reviewed digest for an irreversible step. The scoped apply request was prepared and submitted for that binding. [C01][C02][C03][C04][C05]

## 1. Exact cleanup scope

The `/home` test file matches the Supplement 04 creation receipt 0169. The Toshiba test file matches creation receipt 0172, which also captures its private task directory. The 0180 closeout records both nanosecond modification times. At 22:58:42 Taipei time, receipt 0183 compared their current physical mounts, exact paths, ownership, size, type, link count and modification time. The Toshiba directory had mode `0700` and a single child. The `/home` directory had mode `0700` and contained the sample subset, CUDA operators and staged trial code. [C06][C07][C08][C09][C10]

| Target | Owner | Size B | Observed modification time, Taipei |
| --- | --- | ---: | --- |
| `/mnt/toshiba/allen0814/cl722_supp04_20261129` | `thsxw` | 4,096 | 22:19:49.133851203 |
| `/mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin` | `thsxw` | 17,179,869,184 | 22:21:23.537053682 |
| `/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin` | `thsxw` | 17,179,869,184 | 22:21:00.727279982 |

The local rehearsal exercised the apply control flow against in-memory path metadata. The valid fixture removed the exact Toshiba file and empty task directory and the exact `/home` test file. The fixture retained the `/home` task directory and eight staging artifacts. Extra Toshiba content and a one-nanosecond change to the `/home` file's modification time each caused a refusal before a delete call. The narrower file-identity self-test also rejected a symlink, an owner change, a link-count change and a size change on each test file. [C05][C11][C12][C13]

**Cleanup status: awaiting executable binding.** No live deletion was sent. Preflight available bytes were 3,095,247,294,464 B on `/mnt/toshiba` and 4,289,792,667,648 B on `/home`. These are pre-deletion observations. The two files, the Toshiba task directory, and the staged `/home` items were present in the audit. Post-delete listings and free-space observations are pending the actual cleanup. [C05][C10][C19][C20][C21][C23]

## 2. Read-only 241 GPU 1 process identification

The paired GPU 1 queries on the bound RTX 5090 found zero compute contexts under `thsxw` (UID 1000090) at 22:55:24 and 23:02:00. The historical `thsxw` PID 3236535 held 4,408 MiB on that GPU and had elapsed 833 seconds in the 22:28 closeout. Its `/proc` entry was absent at 22:56:02. The prior elapsed reading places its approximate start at 22:15 Taipei time. No historical `ps -o lstart`, full command line, working directory or parent chain was available from these observations. The read-only journal query on exact PID, UID and time yielded no entries. The scoped local PID search in the CL722 folder found the prior delivery and reviewer gate, which record occupancy. A T5 line cannot be attributed from that evidence. No process was signaled during the readbacks. [C08][C14][C15][C16][C17][C18][C22]

## 3. Later WOMD determinism acceptance

If the final training host for WOMD is 241, the short determinism acceptance segment for WOMD runs on 241. The Supplement 05 scope is cleanup and process identification. [C01][C02]

## Records

The numbered SSH receipt directories preserve the request, exit status, stdout, stderr and their SHA-256 digests. The binding output, acceptance plan, and rehearsals are under `records/supp05_20261129`. The scope scan identifies the candidate executable's two deletion call sites. The apply request is present in the script inventory, with no associated live apply receipt. [C09][C10][C11][C12][C13][C15][C16][C17][C19][C20][C21][C22]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_05_CLEANUP_AND_GPU1_PROCESS.md | 79b11648da5832ee8ac9762d5e4f5b27abf8d67308ac4136b1c0771aa5b9d9a8
C02 | sha | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2251_accept_delete_testfiles_gpu1_process.md | dd8d55a4239865f5fb4dba7ffb5ad04c99c9e6bc3690524e8f84136800db47d0
C03 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | T5\cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\cleanup_apply_241.sh | d8d346e735a2f19959f412cd1b8f55f40479493f5d284c5b9d7d095e398d1ad9
C06 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0169_10.4.42.241\stdout.txt | 590fc28f6d6f5e0a35409a3b21611c6611604fd787a1fc470539cc0e3b930661
C07 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0172_10.4.42.241\stdout.txt | cef067970c65f583fdc7158bc5b78592d72e09dd5199bb6aa89e20fdd4dda6b6
C08 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0179_10.4.42.241\stdout.txt | 344df900b0190dcc3c2635f8f6f17fd941dbb6a6eaa1f022747518f6bc9dc391
C09 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0180_10.4.42.241\stdout.txt | 4ef4866ffa717b62aef6725dadfed132e5f8bf98eff72da507a0152b3b3a2276
C10 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0183_10.4.42.241\stdout.txt | 36cb6e4b25bdec9971a4ddc1884713be3e054e2ba970e19b2fbd84e5228b0655
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\acceptance_plan.md | 78c0f60c24cc8063360c5cccd87d205cac8084cc2398d052f1fb7060259fe5b3
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\cleanup_rehearsal.txt | 52dc9c7d20bec5d3854fee3e4c116b9c84df93099a40af7903c79b0e984219bf
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\self_test.txt | d4b3a4386a74d51ea847c4c19cae41b4f0e1d386eeb528da3c49929ac5a8c04d
C14 | sha | T5\cl722_mtr_trial_dispatch\supp05_gpu1_process_241.sh | a048d061e2cd5160b735e7745568c5a90ab42518ba4f25c421fa5df0c1dc2aa3
C15 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0181_10.4.42.241\stdout.txt | 7c542384abc64b0a4d47c5fa29becea628807cb2aaa38ae2665b94f114120b79
C16 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0182_10.4.42.241\stdout.txt | 31fc83e8b8ad61afc6b1f783702e7ad5a7895a36674151f3f79e48f8aa35bc04
C17 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0184_10.4.42.241\stdout.txt | 76983bd75e3dc455559693cac0b131494c3b8275b7234bf208f054ab2d995dca
C18 | sha | T5\cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 6d6d6919e81a31b4005032832bd1fbd6efbf28bce871015529179a13cd2984b4
C19 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\creation_bindings.txt | 00bfc63c4c2588dc929d7fc6ba26ca24b5488e62d6c992e8df460af76d04f0d7
C20 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\readback_receipts.tsv | e9d909a7be992b05ba43cb89c180ae79494aad23ec226717960c9629cfc5c919
C21 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\readback_scan.txt | 2bef40dc81e0acf49bfecad0f690d5553f1051853a0e5051731efefb0e5f04cb
C22 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0185_10.4.42.241\stdout.txt | eac96f5b80995f808acf4948d140696a9c661b3ebc1420810fbb4021596cc3e4
C23 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\cleanup_audit_241.sh | 99cb14c6b6f81b7ddb438839c76b837a32284eafa290a3af285cefbcd5224437
```
