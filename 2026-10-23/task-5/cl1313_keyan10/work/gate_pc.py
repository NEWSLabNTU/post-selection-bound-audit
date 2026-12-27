from c13 import *
from closed12 import fullcheck
S=X/'wf'
fullcheck(X/'REQUEST_WF_CL1313.md')
targets=[S/'pc_once.py',X/'OWNER_PC.txt',V/'review_pc.txt',X/'REQUEST_WF_CL1313.md',S/'SOURCE.tsv',V/'wf_review.txt',S/'ingress_r3.py',D/'wf/artificial_r2.py',D/'wf/positive_r2.py',p(21)]
assert not (X/'WF-PC-CL1313-a01').exists()
assert h(targets[0])=='329af29334e8482fbec2f15eb3bf785947f5fd7e4b445dee5b77cd285e9a3bff'
assert h(targets[1])=='82f680055889b5785b68e5ffa8b48099fcb95310d8f34aadbd79f2f8bf35d7b5'
assert h(targets[4])=='8b6eec20822e9c72ce5476bc68ac1c0063fbf07daef1c8c0c0b16b68b4dd3b50'
for line in t(targets[4]).splitlines():
 d,x=line.split('\t')
 assert h(T/x)==d
out=X/'RUN_PC_CL1313.md'
body="""# CL1313 · Wayformer artificial control
Tier 1 - A misbound input invalidates this one diagnostic. Preserve the attempt and report the discrepancy.
Action: run pc_once.py [C01]

Owner permits one local CPU call WF-PC-CL1313-a01 under lines 13–19. No network, experiment data, labels, training files, other model or GPU. [C02][C04]
Research-core CL635. Use python -IB on the approved synthetic runner. Arguments in order are the verified runner, owner and review digests. The coordinator compares the review and manifest before invocation. [C01][C02][C03][C05]
Check the null, planted and grouped permutation arms using independently fitted discrete choices and eight paired quantities. Retain all results without adjustment. [C06][C07][C08][C09][C10]
Write once in cl1313_keyan10/WF-PC-CL1313-a01. Keep administrative stdout, stderr and the outer exit under work. No repeat on error. This is a diagnostic only. [C01][C04]

```claims
"""
for i,x in enumerate(targets,1):
 typ='exec' if i==1 else 'sha'
 body+=f'C{i:02d} | {typ} | T5\\{x.relative_to(T)} | {h(x)}\n'
with out.open('x',encoding='utf8') as f:f.write(body+'```\n')
print(h(out),[h(x) for x in targets[:3]])
