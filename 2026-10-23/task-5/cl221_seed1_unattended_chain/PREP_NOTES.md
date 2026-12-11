# CL221 prep notes (executor working notes, written 2026-11-15 evening)

Read after any context compaction together with CHAIN_STATUS.md.

## Infra
- 243: Windows OpenSSH `C:\Windows\System32\OpenSSH\ssh.exe -i C:\Users\12254\.ssh\id_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=yes`; host key in known_hosts line 5. `ssh_log.py` also accepts 10.4.42.243 (uses PATH ssh).
- 241: all remote calls via `T5\cl131_post_seed2_tools\phase_b\ssh_log.py 10.4.42.241 --script FILE` (last # before CL221 was 178).
- Poll: `cl221_seed1_unattended_chain\poll_243.py <minutes>`; exit 0 finished, 10 segment end, 20 abnormal/unclear, 30 VPN stop, 40 past 12:00. Logs POLL_LOG.jsonl / VPN_LOG.jsonl.
- User ruling SUPPLEMENT_01 (9b26e358…): append-only to DEV_TRUTH_ACCESS_LOG.md and ssh_log index allowed.

## CL181 (v4) = CL165 + CL166 for seed 1
- 243 read-only script: `cl181_seed1_labelfree_and_gate\s1_check_243.sh` (ls/stat/tail/sha256sum/cat only; no ps, no python). Process-exit judged from terminal.json + run_end_record (ps not in allowed list) -> disclose.
- Then second 243 read: runs/<run_id>/run_end_record.json, run_events.jsonl (peak mem lines via tail), step_log_rank0.jsonl via `tail -n 5516` (expect 1 line epoch 99 + 5515 lines epoch 100; seed 3 had 5515 steps), then scp checkpoint 243 -> local ckpt\ -> 241 formal_s20261006/ckpt/; SHA each hop == lineage last checkpoint_sha256.
- Lineage fields: kind (run_start / checkpoint_complete), epoch, prev_same_branch{checkpoint_sha256,epoch}, checkpoint_path, checkpoint_sha256. terminal.json normal: state completed_finished, terminal_state finished, completed_epochs 100.
- Templates in `cl181_seed1_labelfree_and_gate\tpl\` (sed from CL165/CL166): placeholders __CKNAME__, __CKSHA__, __LEDGERHDR__. s1_copy on 241 replaced by scp flow (ckpt dir must be created; C must not pre-exist? CL165 s1_copy created C; s2_setup refuses if C/code exists).
- Gate step 0: compare 243 `job_payload.json` (deploy root) common.bound_source_sha256 vs 241 bound_seed2.json (16 files). Only `common.bound_source_sha256` counts (template.fields one is a field description).
- Gate tests: local `T5\cl149_seed2_usability_gate\test_cl149_gate.py` (a8efd905…) 4/4 on cl149_gate.py 3233149544….
- Gate A1 must be byte-identical f0bb7b64…; expect identities e20e418b….
- Gate pass = both upper 95% bounds < 0.

## CL182 (v5)
- §1 scoring as CL167: cl131.scoring (CPU), consistency `cl167_consistency.py WINDOWS GATE_PER_WINDOW GATE_RESULT SCORER_DIR` (TOL 1e-9, 795 rows) runs unchanged; descriptives via unchanged `cl167_wrap.py` (cb7b0d38…) + cl152_desc.py (072fa085…), values read from files. cl152 unit tests 19/19 on deployment.
- Each truth read = own DEV_TRUTH_ACCESS_LOG entry (seed 1, scoring).
- §2 store as CL169 (cl169_store.py cfdd44d3…, purpose scoring, only center_gt_trajs/_mask) -> store_s1.npz on 241; check vs actions.csv.
- §2b: ADDENDUM_07 8f00ad6a OK; CL169 wrappers cl169_wrap155.py / cl169_wrap158.py; readings 甲 (m=3.2495481599264366) and 乙 (0.01×seed-1 S0 mean); wrapper tests (addendum 7 item 4) first; no new truth read.
- §3 B6: cl178_b6.py ad152d17 unchanged; preflight (no truth) may run parallel to §1; run1/run2 only after window_quantities.csv SHA checked; each run = own access-log entry (seed 1, B6, run1/run2); byte-identical check.
- SHA256SUMS_CL182.txt must list 5 241 absolute-path entries exactly once each.
## CL183
- wrappers frozen: wrap_cl168 23967589…, wrap_cl176 73866feb…, binding 79d25e9b…, REPORT_CL189 a4818de5…; template argv in cl189_real_tests.py; --m-mm 3.2495481599264366; specs list::SHA256SUMS_CL182.txt::<241 abs path>.
- 241 write only new /home/thsxw/cl131/cl183_seed1/. CPU only. No truth reads.
