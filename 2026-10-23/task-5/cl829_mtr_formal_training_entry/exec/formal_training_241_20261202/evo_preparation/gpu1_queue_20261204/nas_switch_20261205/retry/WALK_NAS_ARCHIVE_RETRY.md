# NAS archive retry continuation — 2026-12-05 12:21

Tier 2 - An incorrect resume could waste registered training or miscredit a checkpoint; recover from retained originals, qualified lineage and exact attempt records.
Action: launch T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\launch_retry.sh

The owner directly authorizes NAS archival waits, reopening and supplemental transfer while retaining 241 checkpoints and crediting completed epochs. Existing three-seed scientific authorization remains the basis; this is an operational continuation [C01][N01].

Input: host 241, seed 20261006 attempt a0005's qualified epoch-3 checkpoint, global step 5703, and its frozen parent chain. The existing native stop occurred after completed publication. Target parsing, application loading and checkpoint qualification passed; the canonical scientific binding equals the parent [C02]. The next native attempt is a0006, resuming epoch 4; fresh seeds 20261007 and 20261008 remain in the finite serial order. The remaining scientific allowance is 37 + 40 + 40 epochs [C02][C05].

Writes: new package `/home/thsxw/mtr_formal_241/evo_nas_retry_20261205`, new work root `/home/thsxw/mtr_formal_241/formal_training_nas_retry_20261205`, task control `/home/thsxw/mtr_formal_241/nas_retry_20261205`, and a0006's fresh run output. Existing NAS destinations and later-seed output identities are retained. Existing server checkpoints and PC payloads are retained [C01][C02][C05][C06].

The changed publisher retains a NAS partial, verifies its prefix against the original, appends the remainder, performs full-file SHA and per-tensor readback, and writes matching receipts before returning [C03]. Transient archive errors enter a wait/reopen loop rather than requesting another training epoch [C04]. Its separate attempt window uses source bytes and a conservative planning rate; the total archival wait remains open across retries, with archive duration/events recorded independently of batch timing [C04]. Payload or receipt mismatches remain integrity failures [C03].

The finite driver keeps GPU1 UUID admission and the original seed sequence. Its post-training NAS receipt readback can wait without launching the completed seed again [C05]. No training auto-restart loop is introduced [C05].

The current shared SSHFS mount is retained. A usable noninteractive credential was not found, and the owner does not recall one. Fully disconnected mounts may require authenticated restoration. The application cannot bypass authentication or force a kernel-stuck filesystem call to return; it retains the saved epoch while waiting [C01][C04][N02].

Acceptance plan was recorded before staging. Candidate generation, staged bytes, unchanged checkpoint caller and parser output were read. Production startup will establish loaded bytes and the next real epoch; a future archive publication and actual outage recovery are still unobserved at this launch decision. S1 and scientific settings are credited within prior acceptance, without additional experiments [C02][C06][C07][N01][N02].

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\OWNER_AUTHORITY.json | f3580cee6c29b19aac39f4fbdf90b4e5b51b034666a163f9c621fc2a9f2dcc74
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5766_10.4.42.241\stdout.txt | b6d6bebfb1d9b284c285e0cfb49332bab7c09495d8eb74e0a11841ba39b9a844
C03 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\mtr_runtime.py | 248 | contains "def _mounted_replica_attempt"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\mtr_runtime.py | 303 | contains "def publish_replica"
C05 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\run_three_seeds_nas.py | 33d86e95a7ee1510fb206ee498556924eecb720279de798b38f5103f3055ecb9
C06 | exec | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\launch_retry.sh | 9034033ed00f25609c0e791d4d43bd2b0a9e45dd3d87ecb8eada14f43d4e72e2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\retry\ACCEPTANCE_PLAN.json | 69eada2a7cbd0da03d52c708ed36f0386ad1e04d189a3be120d68fc975e82a07
N01 | nocode | Owner-authorized operational scope and credited prior scientific acceptance; no new scientific criterion or experiment.
N02 | nocode | Explicit applicability limits and future observations, not assertions of completed network-failure validation or uptime.
```
