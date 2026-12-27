"""Step 0 for dispatch e303d32b: digests of dispatch, packet, discipline v4, and the CLAIMS receipt
(only its recorded-digest line and its last line are printed). Read-only; prints observed and expected."""
import hashlib, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
T5 = r'D:\Codex\2026-10-23\task-5'
D = os.path.join(T5, 'cl_mainline_ndpnet_zero_consult_20261219')
DISPATCH_SHA = 'e303d32baa087c20d0780375e6f655da2a1ac7e2457b18222cd12efc33d2ac32'  # given by the owner in chat
ITEMS = [
    ('dispatch', os.path.join(D, 'DISPATCH_FABLE_NDPNET_ZERO_CRITERION_20261219.md'), DISPATCH_SHA),
    ('C01 packet', os.path.join(D, 'PACKET_NDPNET_ZERO_CRITERION_20261219.md'),
     'd3f75bedef788f274f3d1245ae46f8b4fc86516a0ce182161f9da8b0aa64134f'),
    ('C02 discipline v4', os.path.join(T5, 'cl635_skills_release_active', 'DISPATCH_CHECK_DISCIPLINE_v4.md'),
     '32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd'),
]
bad = 0
for name, path, exp in ITEMS:
    obs = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    ok = obs == exp
    bad += not ok
    print('%-18s expected %s | observed %s | %s' % (name, exp, obs, 'MATCH' if ok else 'MISMATCH'))
lines = open(os.path.join(D, 'CLAIMS_DISPATCH_FABLE_NDPNET_ZERO_CRITERION_20261219.txt'),
             encoding='utf-8-sig').read().splitlines()
rec = [l for l in lines if l.startswith('draft sha256')]
got = re.findall(r'[0-9a-f]{64}', rec[0]) if len(rec) == 1 else []
ok = got == [DISPATCH_SHA]
bad += not ok
print('receipt digest line: %r | expected %s | %s' % (rec, DISPATCH_SHA, 'MATCH' if ok else 'MISMATCH'))
last = [l for l in lines if l.strip()][-1]
ok = last == 'RESULT: PASS'
bad += not ok
print('receipt last line  : %r | expected %r | %s' % (last, 'RESULT: PASS', 'MATCH' if ok else 'MISMATCH'))
print('compared 5 items, mismatches %d' % bad)
sys.exit(1 if bad else 0)
