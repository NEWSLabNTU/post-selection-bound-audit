"""CL1176: add the access block the gate asks for, the note on the executor's own reference run, and one odd phrase."""
import hashlib, sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_text(encoding='utf-8')
ACC = r'''```access
READ   | pc  | T5\cl1176_ruling_ndp_startcheck_baseline_index_order
READ   | pc  | T5\cl1175_approval_118_dense_main_rewrite_ctrain_resume_ndp07_path
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
```

```claims
'''
pairs = [
    ('只读训练集，不读评估标签，删不掉什么，重跑约一小时', '只读训练集，不读评估标签，不删任何文件，重跑约一小时'),
    ('你还没有来问，我从你的运行记录里看到的；第 2 节按你做到哪一步接着做，已经做过的不重做 [N01]。',
     '你还没有来问，我从你的运行记录里看到的。你 12:21 已经在用同一个办法重出参照 [C21]，和第 1 节的裁定一致；接着往下做，做过的不重做 [N01]。'),
    ('C19 | sha | T5\\cl635',
     'C21 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1148_ctrain\\code_07\\cpu_reference.py | ' + sys.argv[2] + '\nC19 | sha | T5\\cl635'),
    ('```claims\n', ACC),
]
for a, b in pairs:
    n = t.count(a); print('found', n, 'expected 1')
    if n != 1: sys.exit(1)
    t = t.replace(a, b)
p.write_bytes(t.encode('utf-8')); print(hashlib.sha256(p.read_bytes()).hexdigest())
