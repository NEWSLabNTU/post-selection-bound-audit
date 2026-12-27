"""CL1014 phase A step 0: check every digest the dispatch binds, plus the bound UniTraj copies; print observed and expected."""
import hashlib, sys, datetime
T5 = 'D:/Codex/2026-10-23/task-5/'
ROWS = [
    ('dispatch', 'cl1014_wfwomd_p5_and_n0_gates/DISPATCH_CL1014_WFWOMD_P5_PHASE_A.md', '28daa252bb944228f6d8e6b24bb9c9e000822b5e3790557f4abfad815e70799a'),
    ('ruling CL1018', 'cl1018_womd_noise_after_main_reads/RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md', '5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4'),
    ('C01 stop report', 'cl992_wayformer_womd_training_package/s3_exec/line_todo_20261211/STOP_P5_STEP0_CL1013_20261211.md', 'be7bc2cbcc97cd40d6ba3f5e43809c029c094e56a762ab964acbad04c8ec2b99'),
    ('C02 ssh_log.py', 'cl131_post_seed2_tools/phase_b/ssh_log.py', 'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
    ('C11 MTR builder', 'cl722_mtr_trial_dispatch/records/supp06_20261129/womd_eval_history_candidate_241.sh', 'b55d0073b7e533866e384fe28ecf4d984a3c54fa6f81fcd06dad1dea1fabd47a'),
    ('C12 MTR rehearsal', 'cl722_mtr_trial_dispatch/records/supp06_20261129/womd_eval_preflight_rehearsal_241.sh', '611c31a6be0769211f688259de623538895e6d476470a80bdbfa038c8858e105'),
    ('C13 access-log form', 'cl722_mtr_trial_dispatch/records/supp06_20261129/womd_eval_published_access_append_20261130.md', 'e48f1810531f18a183f110ec2022d662b22b6b2c1aeeee41eb80dcb240ecbb59'),
    ('C15 discipline v4', 'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md', '32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
    ('bound base_dataset.py', 'cl992_wayformer_womd_training_package/s3_exec/phase_b/code_from_142/unitraj/datasets/base_dataset.py', 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'),
    ('training writer s3_write_wf.py (deploy 1)', 'cl992_wayformer_womd_training_package/s3_exec/phase_b/scripts/s3_write_wf.py', None),
    ('W writer copy run_dynamic_autobot_sample.py', 'cl992_wayformer_womd_training_package/s3_exec/phase_b/records/e_files_6139/E/run_dynamic_autobot_sample.py', '74afc0e0ab19a556c31a64ed2f104ad7385ad2f24884650aa6542d7e48779e9c'),
]
print('CLOCK', datetime.datetime.now().astimezone().isoformat())
bad = 0
for name, rel, want in ROWS:
    got = hashlib.sha256(open(T5 + rel, 'rb').read()).hexdigest()
    if want is None:
        print('INFO %-45s observed=%s (deploy-1 manifest prefix f6d80ea3ed08)' % (name, got)); ok = got.startswith('f6d80ea3ed08')
    else:
        ok = got == want
        print('%s %-45s observed=%s expected=%s' % ('OK  ' if ok else 'FAIL', name, got, want))
    bad += not ok
print('RESULT', 'PASS' if bad == 0 else 'FAIL %d' % bad)
sys.exit(1 if bad else 0)
