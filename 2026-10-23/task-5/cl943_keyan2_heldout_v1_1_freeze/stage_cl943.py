"""CL943: build the push staging folder and its digest list. Refuses to overwrite. Changes nothing outside staging/."""
import hashlib, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
NAME = 'push_cl943_heldout_v1_1'
DST = os.path.join(HERE, 'staging', NAME)
FILES = [
    ('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md', 'd6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052'),
    ('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md', '3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164'),
    ('cl943_keyan2_heldout_v1_1_freeze/RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md', None),
    ('cl940_keyan2_heldout_v1_1_candidates_r11/CANDIDATE_CL940_HELDOUT_SUPPLEMENT_DISPLACEMENT_r11.md', 'c9ad8286c4cca5ceaecae1834d441a51336f63b0714001e1f8b3ee1af6bf19ed'),
    ('cl940_keyan2_heldout_v1_1_candidates_r11/HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r8.md', '92e62f553653274feb14241652cffe4a5e7ab0bc84f86278124519d3969e510e'),
    ('cl924_recheck_heldout_r5/DESIGN_CL924_HELDOUT_DISPLACEMENT_SHARE_r3.md', '3e8564e75d569972dbb18ea1f3f507a5415cdaab0535a4af063e378d197e4480'),
    ('cl924_recheck_heldout_r5/RECHECK_CL924_HELDOUT_r5.md', '05a1f1751f157f41332f44005ca194aa61c479517a19b0cf3b9d08bcb5955a0c'),
    ('cl915_autobot_independent_review/REVIEW_CL915_HELDOUT_SUPPLEMENT.md', 'f5b943374eab4c4015a72882f0deedfce89892e93571aa090e4ba64d02586721'),
    ('cl936_autobot_document_review/CHECK_CL936_WHOLE_DOCUMENT.md', 'd5f1b0ea38247c7c79e95770e8a41a4f2f734f261c45a3d3431e74688550d0ab'),
    ('cl939_autobot_revision_review/CHECK_CL939_r10.md', '0020f46adb3a959544c4ac010bd438aaec99d8837fba3c854fcc780cc5e75284'),
    ('cl941_autobot_final_review/CHECK_CL941_r11.md', '89bd1a8acd78a8eb9f59c498f9d21f978567bd0648f5c5f6bed594746b1b1a7e'),
    ('cl938_keyan2_gate_whole_document_check/GATE_CL938_WHOLE_DOCUMENT_CHECK.md', '4874414391e423d0e663e95d25980acf3bd9cb21cd594b09fa8cfae8d68b14cb'),
]


def sha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


assert not os.path.exists(DST), 'staging exists'
os.makedirs(DST)
rows = []
for rel, want in FILES:
    src = os.path.join(T5, *rel.split('/'))
    got = sha(src)
    assert want is None or got == want, 'digest differs: ' + rel
    out = os.path.join(DST, *rel.split('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    shutil.copyfile(src, out)
    assert sha(out) == got
    rows.append((rel, got))
shutil.copyfile(os.path.join(HERE, 'README.md'), os.path.join(DST, 'README.md'))
rows.append(('README.md', sha(os.path.join(DST, 'README.md'))))
rows.sort()
with open(os.path.join(DST, 'SHA256SUMS.txt'), 'w', encoding='utf-8', newline='\n') as f:
    for rel, d in rows:
        f.write('%s  %s\n' % (d, rel))
print('rows', len(rows))
print('sums', sha(os.path.join(DST, 'SHA256SUMS.txt')))
for rel, d in rows:
    print(d, rel)
