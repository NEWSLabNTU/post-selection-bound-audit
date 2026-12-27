"""CL1176: the third seed's line has arrived; say three seeds instead of two, and bind it."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
pairs = [
    ('处理器改成“按序号取前 300 个”以后，06、07 两颗和卡的最大差不到 1e-4 m，首选全部相同 [C06][C07]。',
     '处理器改成“按序号取前 300 个”以后，三颗和卡的最大差都不到 1e-4 m，66 条首选全部相同 [C06][C07][C20]。'),
    ('5. 第三颗在诊断里差得不一样，或 `--other-seed` 一例也判过了，就停下报我 [N01]。',
     '5. 有一颗在新参照下没过，或 `--other-seed` 一例也判过了，就停下报我 [N01]。'),
    ('C19 | sha | T5\\cl635',
     'C20 | output | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1148_diag_07 | regex ^CPU with the first ones in index order against the card 20261008 largest difference m 4.28e-05 over 1e-4 0 over 1e-2 0 same first choice 66 of 66 | exactly 1\nC19 | sha | T5\\cl635'),
]
for a, b in pairs:
    n = t.count(a); print('found', n, 'expected 1')
    if n != 1: sys.exit(1)
    t = t.replace(a, b)
p.write_bytes(t.replace('\r\n', '\n').encode('utf-8')); print(hashlib.sha256(p.read_bytes()).hexdigest())
