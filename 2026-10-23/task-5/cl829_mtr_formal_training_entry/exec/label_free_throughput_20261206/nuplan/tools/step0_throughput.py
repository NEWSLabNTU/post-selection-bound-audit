"""Step 0 for DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT (nuPlan host segment).

Prints observed vs expected for: the received dispatch digest, its adjacent PASS receipt, the dispatch's sha/exec
claims, the real-window input package and the formal-entry files the derived scripts will import.  Rows with
expected=OBSERVED_ONLY have no governing digest; their observed value is recorded here for later binding.
"""
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
SCHED = T5 / 'cl858_handoff_wayformer_review_4/schedule_20261206'
DISPATCH = SCHED / 'DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT.md'
RECEIPT = SCHED / 'CLAIMS_DISPATCH_CL829_FIRST_CHECKPOINT_LABELFREE_THROUGHPUT_2.txt'
RECEIVED = '9b8671ff4480568bd95f50f3dd45e557bd7b67a46820896bf1238af096bd0694'
LFE = 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry'
A2 = 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002'
ER3 = 'cl829_mtr_formal_training_entry/exec/entry_r3'

ROWS = [
    # (label, relative path, expected digest, origin of the expected value)
    ('C02', 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md',
     '291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d', 'dispatch claim C02'),
    ('C03', 'cl992_wayformer_womd_training_package/S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md',
     '2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f', 'dispatch claim C03'),
    ('C04', LFE + '/work/entry.py', '3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe', 'dispatch claim C04 (exec)'),
    ('C05', LFE + '/work/mtr_adapter.py', '34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5', 'dispatch claim C05'),
    ('C06', LFE + '/real_window/mtr_source_readback/HANDOFF_RAW_LEDGER.md',
     '323441135d0c64c72cc5a3ba65126e257951a47037792b9f8696fd49693b6e3e', 'dispatch claim C06'),
    ('C07', 'cl722_mtr_trial_dispatch/supp06_womd_eval_history_241.py',
     '24ff71a599389fcc0452d0fc3687867c17f2c5ab973620ccc7cba0c624073486', 'dispatch claim C07'),
    ('C09', 'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md',
     '32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd', 'dispatch claim C09'),
    ('INPUT', LFE + '/real_window/mtr_source_readback/raw_run_01/input/INPUT.json',
     '4a9446508a69fe5510b9c7dbcdf54873028ea064bd806f4cb1eeeb4329d8229e', 'C06 claim C03'),
    ('HISTORY', LFE + '/real_window/mtr_source_readback/raw_run_01/input/history.npz',
     'c1eae6b893d636a5ed5f7b8645dfc03bc1a79db773d27cd5911499fa484eedc5', 'INPUT.json windows[0].sha256'),
    ('RUNNER', LFE + '/real_window/mtr_source_readback/run_raw_window.py',
     'b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b', 'C06 claim C05'),
    ('A0002_CONFIG', A2 + '/MTR_NUPLAN_S20261006_NAS_A0002.json',
     '844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24', 'launch_06_nas_a0002.py SHA constant'),
    ('TRAIN_ENTRY', ER3 + '/train_entry.py', '1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0',
     'a0002 config entry_code_sha256'),
    ('MTR_RUNTIME', ER3 + '/mtr_runtime.py', '30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b',
     'a0002 config entry_code_sha256'),
    ('ENTRY_CONFIG', ER3 + '/entry_config.py', 'e2c900f0eceea096fbc2bad2240709a4d9f6c9a0d9df03f665799f1b48306548',
     'a0002 config entry_code_sha256'),
    ('ENTRY_CHECKPOINT', ER3 + '/entry_checkpoint.py', '1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6',
     'a0002 config entry_code_sha256'),
    ('OBSERVE_SH', 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_run/a0002/observe.sh',
     '11df8d7959f7e95f43aa32e3a28b6142aa40664946caf27ac9a27f666febeb2f', 'HANDOFF_CL829_A0002 claim C04'),
    ('EDITOR', LFE + '/work/editor.py', 'OBSERVED_ONLY', 'no governing digest'),
    ('CL131_INIT', 'cl131_post_seed2_tools/tools/cl131/__init__.py', 'OBSERVED_ONLY', 'no governing digest'),
    ('CL131_COMMON', 'cl131_post_seed2_tools/tools/cl131/common.py', 'OBSERVED_ONLY', 'no governing digest'),
    ('CL131_LEDGER', 'cl131_post_seed2_tools/tools/cl131/ledger.py', 'OBSERVED_ONLY', 'no governing digest'),
    ('TRIAL_EVAL', 'cl722_mtr_trial_dispatch/trial_eval.py', 'OBSERVED_ONLY', 'no governing digest'),
    ('TRIAL_STATS', 'cl722_mtr_trial_dispatch/trial_stats.py', 'OBSERVED_ONLY', 'no governing digest'),
]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else 'missing'


def main():
    bad = 0
    got = sha(DISPATCH)
    ok = got == RECEIVED
    bad += not ok
    print(f'DISPATCH observed={got} expected={RECEIVED} {"MATCH" if ok else "DIFF"}')
    lines = RECEIPT.read_text(encoding='utf-8').splitlines() if RECEIPT.is_file() else []
    last = lines[-1].strip() if lines else 'missing'
    ok = last == 'RESULT: PASS'
    bad += not ok
    print(f'RECEIPT last_line observed={last!r} expected=\'RESULT: PASS\' {"MATCH" if ok else "DIFF"}')
    rec = [s for s in lines if s.startswith('draft sha256 after fill:')]
    rec_val = rec[0].split(':', 1)[1].strip() if rec else 'missing'
    ok = rec_val == RECEIVED
    bad += not ok
    print(f'RECEIPT recorded_digest observed={rec_val} expected={RECEIVED} {"MATCH" if ok else "DIFF"}')
    manifest = json.loads((T5 / LFE / 'real_window/mtr_source_readback/raw_run_01/input/INPUT.json').read_text(encoding='utf-8'))
    w = manifest['windows']
    print(f'INPUT windows={len(w)} file={w[0]["file"]} manifest_sha={w[0]["sha256"]} '
          f'slots={len(w[0]["meta"]["slot_ids"])} candidates={len(w[0]["meta"]["cand_ids"])} window_id={w[0]["meta"]["window_id"]}')
    for label, rel, want, origin in ROWS:
        got = sha(T5 / rel)
        if want == 'OBSERVED_ONLY':
            print(f'{label} {rel} observed={got} expected=OBSERVED_ONLY ({origin}) {"RECORDED" if got != "missing" else "DIFF"}')
            bad += got == 'missing'
            continue
        ok = got == want
        bad += not ok
        print(f'{label} {rel} observed={got} expected={want} ({origin}) {"MATCH" if ok else "DIFF"}')
    print(f'TOTAL diff={bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
