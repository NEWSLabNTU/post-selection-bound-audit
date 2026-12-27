import hashlib
from pathlib import Path
D = Path(__file__).resolve().parents[1]
P = r'T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020'
t = (D / 'drafts/B2B_draft.md').read_text(encoding='utf-8')
for a, b in (('@REC', P + r'\records'), ('@P', P), *(('@SHA_' + n, hashlib.sha256((D / 'code/p7f' / (n + '.py')).read_bytes()).hexdigest()) for n in ('action_ledger', 'waiter'))):
    t = t.replace(a, b)
(D / 'drafts/B2B_expanded.md').write_bytes(t.encode())
