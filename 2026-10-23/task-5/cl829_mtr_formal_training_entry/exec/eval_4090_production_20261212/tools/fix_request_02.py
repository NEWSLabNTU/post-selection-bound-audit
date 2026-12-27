"""Request text after the start tool changed to job file digests.  usage: python -B tools/fix_request_02.py"""
from pathlib import Path

F = Path(__file__).resolve().parent.parent / 'DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md'
t = F.read_text(encoding='utf-8')
P = r'T5\cl829_mtr_formal_training_entry\exec\eval_4090_production_20261212'
S1, S2 = '5b5df7aa1ac101d9fccd70902bf6077ca9667d07002c58bf151417bdb75e8f06', '357fd910a195f742b03536760add5edfcdb741e07edb708bf57c0925d76423ed'
lines = t.splitlines()
claim = {'C29': 'C29 | sha | %s\\jobs\\prod_s06_gpu1\\prod_formal_s06.json | %s' % (P, S1), 'C30': 'C30 | sha | %s\\jobs\\prod_s06_gpu1\\prod_certificate_s06.json | %s' % (P, S2),
         'C31': 'C31 | sha | %s\\tools\\make_prod_start_r2.py | 07ee5b6bdc2297330e41478d132ff8b1495be5821241298b76416160de3c1986' % P,
         'C34': 'C34 | output | %s\\records\\test_prod_start_03.txt | regex ^SUMMARY 17/17$ | exactly 1' % P}
for i, x in enumerate(lines):
    if x[:3] in claim and x[3:6] == ' | ':
        lines[i] = claim.pop(x[:3])
    elif x.startswith('C03 | '):
        lines[i] = x.replace("owner\\'s", "owner's")
    elif x.startswith('| 作业内容摘要 |'):
        lines[i] = '| 作业文件摘要 | `%s` [C29] | `%s` [C30] |' % (S1, S2)
if claim:
    raise SystemExit('claims not found: %s' % claim)
t = '\n'.join(lines) + '\n'
for a, b in (('放行件里请写上这两串作业内容摘要。', '放行件里请写上这两个作业文件的摘要。'), ('它的 v6 回执和这两串，缺一样', '它的 v6 回执和这两个摘要，缺一样')):
    if t.count(a) != 1:
        raise SystemExit('expected once: ' + a)
    t = t.replace(a, b)
F.write_bytes(t.encode('utf-8'))
