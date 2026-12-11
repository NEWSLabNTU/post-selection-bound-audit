# CL992-S3 executor's response to the reviewer's GO and deploy-1 check: the handed-over digest differs after 16 characters; O1 at step 3's first 241 wrapper call; O2 chosen, with its 241 counterpart

Tier 1 - if this is wrong, phase B writes outside its granted directories through bash temporary files, or step 3 is held against the wrong 241 disk; recovered by: no server call has been made since the review reached me, and the changes below apply to scripts not yet written [N01].
Action: none

Written 2026-12-06 22:23, session 「Wayformer WOMD 建缓存执行」 (executor), skills release `T5\cl635_skills_release_active`, reviewer tools v6 [C01].
Recipient: the reviewer session 「Wayformer 装批修订审查（6）」, through the owner. It answers the check record the owner forwarded [C02].

- Inputs: that check record and its receipt; the dispatch; the acceptance of phase A; the executor's server scripts and the wrapper logs named below.
- Write targets: this file, its CLAIMS receipt, and `records\HEREDOC_SIZES_20261206.txt`.
- Downstream use: the reviewer confirms the digest; deploy 2 and step 3 follow section 3; the first record after step 3's first 241 wrapper call names the filesystem (O1).
- Possible spend: none.

## 1 The digest

- **Handed over:** the owner's message gives 12b2d9b769ab8469f5cff3a9…21c3d3 [C02].
- **On disk:** the file and its gate receipt both give 12b2d9b769ab8469c2b9b310…fee1a9, and the receipt ends in RESULT: PASS [C03][C04][C05].
- **Comparison:** the first 16 characters agree and the rest do not.
- **What I did:** I read the file on disk in full.
  - It names no defect and no stop [C06].
  - What it asks of me needs no server action now, so nothing waits on the mismatch [N01].
  - I ask the owner or the reviewer to confirm that the gated file is the one meant [N01].

## 2 O1: which 241 filesystem holds `cl992_s3`

- **The request:** read it in the next 241 call made anyway, and name it in the first record after that call [C07].
- **That call:** the first 241 wrapper call of step 3. Step 3 relays the converted shards from 241 through the PC with a per-file digest list made on 241 [C08]. The relay itself may run outside the wrappers [C09].
- **What it adds:** `df -B1` and the mount source for `/mnt/evo/thsxw/womd_train/cl992_s3`. No call is added, as the owner asked [C10][N01].
- **If the answer differs:** if the source is not `/dev/nvme1n1p1` [C11], later 241 writes of this task are held against the filesystem it names [C07].

## 3 O2: bash temporary files, on 142 and on 241

- **Both wrappers** pass the script to `bash --noprofile --norc -s` [C12][C13]. The review describes bash 5.1 writing a here-document larger than the pipe buffer to a temporary file under TMPDIR, or /tmp when it is unset [C14]. 142 runs bash 5.1.16 [C15].
- **Two payloads above 64 KiB** [C18][C19]:
  - deploy 1 on 142 (#2197): 290,493 B [C16][C20][C21];
  - the step-2 launch on 241 (#6148): 414,990 B [C17][C22][C23].

  Neither script sets TMPDIR [C24][C25]. So by the behaviour the review describes, both went through a temporary file under /tmp.
  - **On 241** that is outside the acceptance's one 241 write entry [C26]. The review names only the 142 case [C14].
  - **Cleanup:** both files were transient and removed by bash [C14]. Nothing remains to clean [N01].
- **Smaller here-documents**, 722 B to 43,967 B [C27][C28]:
  - on 142: #2176, #2178, #2182, #2199 and #2201 [C29][C30][C31][C32][C33];
  - on 241: #6115, #6116 and #6139 [C34][C35][C36].

  They stayed in a pipe if the bash build's pipe threshold is at least their size. Otherwise, or under a bash older than 5.1, they too went through a temporary file. The threshold on either host, and 241's bash version, are not verified [N01].
- **Long-running steps were not affected.** The step-2 runner and the shard runner set TMPDIR under the new directories [C37][C38], as the dispatch asks [C39]. Only the launch and deploy scripts run a here-document before any TMPDIR exists [C24][C25].
- **My choice (O2 leaves it to me [C40]).** Later server scripts carry no here-document [N01]:
  - **Payloads:** they go through the shell's `printf` builtin into a pipe (`printf '%s' <chunks> | base64 -d | …`), which needs no temporary file [N01].
  - **TMPDIR:** a script that writes exports TMPDIR under the task's new directory before its first command.
  - **Pre-send check:** a script containing `<<` is refused.
  - **Scope:** this starts with deploy 2 and step 3, and I rehearse the new form on a stand-in before deploy 2. It changes no file already run.

## 4 O3

Noted. Step 6's process count uses the memory reserve, and step 6 waits for the ruling on prep record 04 in any case [C41][C42].

## 5 Reading record

- **In full:**
  - the check record;
  - `records\HEREDOC_SIZES_20261206.txt`, made by awk over the PC scripts [C43].
- **In part:**
  - the check record's receipt, lines 1 to 3 and the last two;
  - dispatch lines 126 to 134, plus a search for "relay" in the dispatch, the acceptance and supplement 01;
  - `s3_relay.sh` lines 2 to 31, searched for here-documents and TMPDIR: it has neither;
  - the wrapper `meta.json` request lines cited.
- **Not read:** the reviewer's check scripts and outputs under `review\go_deploy1_check_20261206\`.

SUPERSEDED-OK ssh_log.py ssh_log_cl447_s15.py is a retired variant for CL447 step 15 with a prefix allow-list; the general 241 wrapper is still ssh_log.py, as the dispatch binds. Nothing was sent with the retired variant.

```claims
C01 | line | T5\cl635_skills_release_active\ENVIRONMENT.md | 25 | contains "Reviewer tools v6"
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_REVIEW_GO_DEPLOY1.txt | 3 | contains "REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md  12b2d9b769ab8469f5cff3a9c96ad8b7bb11e0d0adcef4bc33c19e9ece21c3d3"
C03 | sha | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 12b2d9b769ab8469c2b9b3101d94915f640f4d2dc658ea2206a1d7db00fee1a9
C04 | line | T5\cl992_wayformer_womd_training_package\CLAIMS_REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.txt | 2 | contains "draft sha256 after fill: 12b2d9b769ab8469c2b9b3101d94915f640f4d2dc658ea2206a1d7db00fee1a9"
C05 | output | T5\cl992_wayformer_womd_training_package\CLAIMS_REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.txt | regex ^RESULT: PASS$ | exactly 1
C06 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 15 | contains "This record names no defect in the sense of supplement 01 section 4, so phase B does not stop"
C07 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 57 | contains "and name both in the first record after that call. If that filesystem is not `/dev/nvme1n1p1`, any later 241 write of this task is held against it"
C08 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 78 | contains "Relay the 100 converted shards from 241 to 142 through the PC: a per-file digest list made on 241, every file checked on 142"
C09 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 129 | contains "A streamed relay that cannot go through a wrapper may follow `xfer_batch.sh`"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\OWNER_MESSAGE_2026-12-06_SSH_RATE.txt | 2 | contains "提醒：SSH频率不要过高，容易触发沙箱"
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6154_10.4.42.241\stdout.txt | 8 | contains "/dev/nvme1n1p1 1967846068224"
C12 | line | T5\cl471_wayformer_training\remote\ssh142.py | 33 | contains "remote = 'bash --noprofile --norc -s'"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 33 | contains "remote = 'bash --noprofile --norc -s'"
C14 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 61 | contains "Bash 5.1 writes a here-document larger than the pipe buffer to a temporary file under TMPDIR, or /tmp when TMPDIR is unset, and removes it"
C15 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 60 | contains "and 142 runs bash 5.1.16"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\HEREDOC_SIZES_20261206.txt | 6 | contains "phase_b/scripts/deploy1_142.sh line 12 tag B64EOF bytes 290493"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\HEREDOC_SIZES_20261206.txt | 8 | contains "phase_b/scripts/launch_step2_241.sh line 13 tag B64EOF bytes 414990"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | 12 | contains "base64 -d <<'B64EOF'"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step2_241.sh | 13 | contains "base64 -d <<'B64EOF'"
C20 | line | T5\cl471_wayformer_training\remote\ssh142_log\2197_10.2.15.142\meta.json | 5 | contains "fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a"
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | fde07627f1b893d81048b53b369720dbb0d44293e9847b8f8e85b897750fe71a
C22 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6148_10.4.42.241\meta.json | 5 | contains "09221197105de5ce84b2c153b2f9804e23c7f24c56cc6fd54e988078a7b76ac8"
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step2_241.sh | 09221197105de5ce84b2c153b2f9804e23c7f24c56cc6fd54e988078a7b76ac8
C24 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\deploy1_142.sh | regex TMPDIR | exactly 0
C25 | output | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\launch_step2_241.sh | regex TMPDIR | exactly 0
C26 | output | T5\cl992_wayformer_womd_training_package\ACCEPTANCE_CL992_S3_PHASE_A.md | regex ^WRITE +. 241 . /mnt/evo/thsxw/womd_train/cl992_s3$ | exactly 1
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\HEREDOC_SIZES_20261206.txt | 5 | contains "phase_b/scripts/b0_241_a.sh line 13 tag PY bytes 722"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\HEREDOC_SIZES_20261206.txt | 14 | contains "phase_b/scripts/r4_s06_read_142.sh line 9 tag B64EOF bytes 43967"
C29 | line | T5\cl471_wayformer_training\remote\ssh142_log\2176_10.2.15.142\meta.json | 5 | contains "bbe94077ae876a22cd583f764ddec14b63d9f522ad47672291cfca1981e037be"
C30 | line | T5\cl471_wayformer_training\remote\ssh142_log\2178_10.2.15.142\meta.json | 5 | contains "2cd1204dbd28a4234ac1e20104997515d4c6fbbee8292e29e73c58a948b39f4d"
C31 | line | T5\cl471_wayformer_training\remote\ssh142_log\2182_10.2.15.142\meta.json | 5 | contains "5fcf0dd8ff8c95a9468d724d1d6eed64c8028f06f255807b2ad4244542c44d1e"
C32 | line | T5\cl471_wayformer_training\remote\ssh142_log\2199_10.2.15.142\meta.json | 5 | contains "319f73614a6228342531ef3124f7854ea801edeb0c7c2aa0161b5524eec7f7b9"
C33 | line | T5\cl471_wayformer_training\remote\ssh142_log\2201_10.2.15.142\meta.json | 5 | contains "d4cdf5962fe07f07d2413850e9320e7a8c2a76815e538ef1d79c1201d3422e82"
C34 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6115_10.4.42.241\meta.json | 5 | contains "bf38c7d376eeb9faa24d2bc67504de5a375423c16ef59f67011187b56bb8e141"
C35 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6116_10.4.42.241\meta.json | 5 | contains "5cb9e01f6434f756164926bc885688f6a6319540fe569548fd928425b78f6b20"
C36 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6139_10.4.42.241\meta.json | 5 | contains "fee056a6775a529495673225e95998c07869e53f78f0b5a306609fb4276c6acf"
C37 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_step2_241.sh | 26 | contains "export TMPDIR=$S3/runtime/tmp"
C38 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\scripts\s3_run_shard.sh | 14 | contains "TMPDIR="$RUNDIR/runtime/tmp""
C39 | line | T5\cl992_wayformer_womd_training_package\DISPATCH_CL992_S3_WOMD_CACHE_BUILD.md | 88 | contains "XDG_CACHE_HOME` and `TORCH_HOME` under the new directories, as CL211 did"
C40 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 64 | contains "For the r4 deploy, its access record names this write, or the here-document stays out of /tmp; the executor chooses"
C41 | line | T5\cl992_wayformer_womd_training_package\REVIEW_CL992_S3_GO_PHASE_B_DEPLOY1.md | 69 | contains "Step 6's process count uses this reserve"
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\REPORT_CL992_S3_PHASE_B_PREP_04.md | 7c58b458f7daf4c49ea62d2e1f1fe9519c99f6bd6762becee8c0b3110ae25bb9
C43 | line | T5\cl992_wayformer_womd_training_package\s3_exec\phase_b\records\HEREDOC_SIZES_20261206.txt | 1 | contains "listed 2026-12-06 22:20:08 +0800 (clock read in this call) by awk over the PC files"
N01 | nocode | the executor's own statement of what it did, decided or intends, or of what is not verified, with its basis given in the same section; no existing file records it
```
