"""Stage the CL992 v1.0 freeze push into the timestamp repository: copy each listed T5 file byte for byte into the push
folder, check every copy against its source by SHA-256, then write SHA256SUMS_push_cl992.txt over every file in the folder
except itself (README included, so README must already be there).
usage: python -I -B -X utf8 stage_push_cl992_v1_0.py T5_ROOT REPO_ROOT
Writes only inside REPO_ROOT/push_cl992_2026-12-08_wayformer_womd_v1_0. Refuses to overwrite a different existing file."""
import hashlib, os, shutil, sys

T5, REPO = sys.argv[1], sys.argv[2]
PUSH = 'push_cl992_2026-12-08_wayformer_womd_v1_0'
P = r'cl992_wayformer_womd_training_package'
L = r'cl992_wayformer_womd_prelaunch'
FILES = [
    ('registration', P + r'\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md'),
    ('registration', P + r'\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_CANDIDATE.md'),
    ('registration', P + r'\CLAIMS_WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_CANDIDATE.txt'),
    ('registration', P + r'\records\CANDIDATE_V1_0_SECTION1_COMPARE.txt'),
    ('registration', P + r'\code\compare_freeze_section.py'),
    ('prelaunch', L + r'\WALK_CL992_WOMD_TRAINING_20261208.md'),
    ('prelaunch', L + r'\CLAIMS_WALK_CL992_WOMD_TRAINING_20261208.txt'),
    ('prelaunch', L + r'\EVIDENCE_CL992_WOMD_TRAINING_20261208.md'),
    ('prelaunch', L + r'\CLAIMS_EVIDENCE_CL992_WOMD_TRAINING_20261208.txt'),
    ('signed', P + r'\WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3.md'),
    ('signed', P + r'\records\OWNER_MESSAGE_2026-12-06_3.txt'),
    ('signed', P + r'\S2_WAYFORMER_WOMD_GPU_FINAL_20261206.md'),
    ('signed', P + r'\records\OWNER_MESSAGE_2026-12-08_V1_0_FREEZE.txt'),
    ('bound', P + r'\ACCEPTANCE_CL992_S3_PHASE_A.md'),
    ('bound', P + r'\REVIEW_CL992_S3_PHASE_B_PREP_02.md'),
]


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


root = os.path.join(REPO, PUSH)
if not os.path.isfile(os.path.join(root, 'README_push_cl992.md')):
    sys.exit('README_push_cl992.md missing: write it first')
for sub, rel in FILES:
    src = os.path.join(T5, rel)
    dst = os.path.join(root, sub, os.path.basename(rel))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.exists(dst) and sha(dst) != sha(src):
        sys.exit('REFUSE differing file already staged: %s' % dst)
    shutil.copyfile(src, dst)
    a, b = sha(src), sha(dst)
    print('COPY %s %s %s' % ('OK' if a == b else 'MISMATCH', a, sub + '/' + os.path.basename(rel)))
    if a != b:
        sys.exit(1)
rows = []
for dirpath, _, names in os.walk(root):
    for name in names:
        full = os.path.join(dirpath, name)
        rel = os.path.relpath(full, root).replace(os.sep, '/')
        if rel != 'SHA256SUMS_push_cl992.txt':
            rows.append('%s  %s\n' % (sha(full), rel))
rows.sort(key=lambda r: r.split('  ', 1)[1])
with open(os.path.join(root, 'SHA256SUMS_push_cl992.txt'), 'w', encoding='utf-8', newline='\n') as out:
    out.writelines(rows)
print('FILES %d' % len(rows))
print('SUMS %s' % sha(os.path.join(root, 'SHA256SUMS_push_cl992.txt')))
