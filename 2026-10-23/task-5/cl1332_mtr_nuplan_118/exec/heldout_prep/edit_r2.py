"""DRAFT_PREP_r2 = r1 with the two claims whose regex held the field separator written as four plain ones.  usage: edit_r2.py"""
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / 'DRAFT_PREP_r1.md').read_text(encoding='utf-8')
P = r'T5\cl1332_mtr_nuplan_118\exec\heldout_prep\ESTIMATE_01.txt'
rows = t.splitlines()
new = []
for r in rows:
    if r.startswith('C19 |'):
        new += [r'C19 | output | %s | regex ^formal_s06 dev 2\.2 h -> held-out 4\.2 h, dev 45\.7 GB -> held-out 88\.8 GB$ | exactly 1' % P]
    elif r.startswith('C20 |'):
        new += [r'C20 | output | %s | regex ^certificate_s06 dev 10\.4 h -> held-out 20\.2 h, dev 45\.8 GB -> held-out 88\.8 GB$ | exactly 1' % P]
    elif r.startswith('C39 |'):
        new += [r, r'C40 | output | %s | regex ^formal_s07 dev 3\.5 h -> held-out 6\.8 h, dev 45\.7 GB -> held-out 88\.8 GB$ | exactly 1' % P,
                r'C41 | output | %s | regex ^certificate_s07 dev 23\.2 h -> held-out 45\.0 h, dev 45\.8 GB -> held-out 88\.8 GB$ | exactly 1' % P]
    else:
        new.append(r)
t = '\n'.join(new) + '\n'
for old, sub in (('4.2 到 6.8 小时 [C10][C19]', '4.2 到 6.8 小时 [C10][C19][C40]'), ('20.2 到 45.0 小时 [C10][C20]', '20.2 到 45.0 小时 [C10][C20][C41]')):
    assert t.count(old) == 1, old
    t = t.replace(old, sub)
(H / 'DRAFT_PREP_r2.md').write_bytes(t.encode('utf-8'))
