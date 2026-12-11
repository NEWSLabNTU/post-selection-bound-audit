"""Step 0 for AMEND_CL824_CL829_NUPLAN_08_MIG: received digest, adjacent CLAIMS, bound files.

Prints observed and expected for every row. Expected values are copied from the
governing texts named in each row (amendment claims block, supplement 06 claims,
06 a0002 release claims, gate claims).
"""
import hashlib
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
AMEND = T5 / 'cl858_handoff_wayformer_review_4/schedule_20261206/AMEND_CL824_CL829_NUPLAN_08_MIG.md'
RECEIVED = 'f675e90ee2c2e11dab22f530102eb7e4b748b82b107bd1bd24b53da50b63c866'  # owner's message
CLAIMS = T5 / 'cl858_handoff_wayformer_review_4/schedule_20261206/CLAIMS_AMEND_CL824_CL829_NUPLAN_08_MIG_2.txt'

ROWS = [
    # (source of expected value, relative path, expected sha256)
    ('amend C02', 'cl992_wayformer_womd_training_package/S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md', '2479fc899a7a381f9a5c05dc2d7612571c7afbccce33b7c6b6b3c9c5c8fe644f'),
    ('amend C03', 'cl824_mtr_4090_determinism_and_hardware/DECISION_CL824_MTR_HARDWARE_DETERMINISM_SCHEDULE_r2.md', '499bdc0515d07922206719ae98b7fc9ddd2a4acf32831b0d3f3b5c01f2071d46'),
    ('amend C04', 'cl829_mtr_formal_training_entry/DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md', '2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd'),
    ('amend C05', 'cl824_mtr_4090_determinism_and_hardware/CHANGE_CL824_WOMD_HOST_241.md', '95350777ec27b4629f8b9daee52dfed077fe9ca8d4f573cf0612241b1b663bc8'),
    ('amend C06', 'cl829_mtr_formal_training_entry/SUPPLEMENT_06_CL829_NUPLAN_07_08_STORAGE.md', 'd594969ab61a7a63cc7d16840d2686106334632a85608b7319c589b93ea7e630'),
    ('amend C07', 'cl858_handoff_wayformer_review_4/nuplan_142_short/GATE_CL829_NUPLAN_142_SHORT.md', '236e9a8fd3fdf289e8ceca0201a8b8b01038d0003bf8b0f40b8580f852218685'),
    ('amend C08', 'cl858_handoff_wayformer_review_4/s1_review/SUPPLEMENT_CL829_S1_MINIMAL_FINAL.md', '1f33e645dd174ebed3a61c1f61c3c52bd299d494a4f3986cfad94e9bf715d04f'),
    ('amend C09', 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/s1/check_attention_s1_real.py', '78952aff544537aaaba0534492c6c9cd95a22fa01a246c04634fc84532cbdefc'),
    ('amend C10', 'cl858_handoff_wayformer_review_4/schedule_20261206/TIMING_BASIS.json', '6e60bf921d872ad1f0b471ae7db83301d88b16eea85cf5a1e16589677f508c49'),
    ('amend C11', 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/run.py', 'e5cc654eb4204b5f9c5ef1b70ad819ae00988c5d786df381f6e73f19eeabe392'),
    ('amend C12', 'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md', '32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
    ('supp06 C02', 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261007_LANDED.json', 'd1388953e2a21e1bbe2a172730822da2c9f975cc2a657fe419b57efddee2d44f'),
    ('supp06 C03', 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261008_LANDED.json', '871164a04c5cda98167e8335f4687a7e354a5e8f9353e26d278b76ab298ea857'),
    ('supp06 C04', 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/WALK_EVIDENCE_NAS_06.md', '2e1d6dab137d17818a09a284224a86e59f109d2fd07f8f8581886d3a8d5965b5'),
    ('delivery C18', 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/MTR_NUPLAN_S20261006_LANDED.json', 'cc1110a18d35270cf13139a1382d9bd5d7cdafeba3a1a6d9cc13c4333d110092'),
    ('a0002 release C04', 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/launch_06_nas_a0002.py', '0d10b05b48a03886ceac2c76661a27e646ecabd63d4773a62bf7a8166bc5d636'),
    ('a0002 release C06', 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/recovery_a0002/MTR_NUPLAN_S20261006_NAS_A0002.json', '844b1be6f1bf9fd5e67e4789a68037d113769179f955fbcc90f5c8fa5b112b24'),
    ('a0002 release C03', 'cl471_wayformer_training/remote/ssh142.py', '03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d'),
    ('WALK_EVIDENCE C04', 'cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/parse_nas_142.py', '6e289b8b97faf2fdee15838b90eb6a8e0f7130d0ed4b7d3468d01b8ad6bf10fa'),
    ('WALK_EVIDENCE C07', 'cl829_mtr_formal_training_entry/exec/entry_r3/mtr_runtime.py', '30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b'),
    ('WALK_EVIDENCE C08', 'cl829_mtr_formal_training_entry/exec/entry_r3/entry_checkpoint.py', '1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6'),
]


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    bad = 0
    got = sha(AMEND)
    ok = got == RECEIVED
    bad += not ok
    print(f'RECEIVED amendment observed={got} expected={RECEIVED} {"MATCH" if ok else "DIFF"}')
    lines = CLAIMS.read_text(encoding='utf-8').splitlines()
    last = lines[-1].strip() if lines else ''
    rec = [s for s in lines if s.startswith('draft sha256 after fill: ')]
    rec_sha = rec[0].split(': ', 1)[1].strip() if len(rec) == 1 else 'none'
    ok = last == 'RESULT: PASS'
    bad += not ok
    print(f'CLAIMS last_line observed={last!r} expected={"RESULT: PASS"!r} {"MATCH" if ok else "DIFF"}')
    ok = rec_sha == RECEIVED
    bad += not ok
    print(f'CLAIMS recorded_digest observed={rec_sha} expected={RECEIVED} {"MATCH" if ok else "DIFF"}')
    for source, rel, want in ROWS:
        p = T5 / rel
        got = sha(p) if p.is_file() else 'missing'
        ok = got == want
        bad += not ok
        print(f'BIND {source} {rel} observed={got} expected={want} {"MATCH" if ok else "DIFF"}')
    print(f'TOTAL rows={3 + len(ROWS)} diff={bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
