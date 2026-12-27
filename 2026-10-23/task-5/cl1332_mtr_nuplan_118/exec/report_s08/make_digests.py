"""DIGESTS_S08.txt: digests of the seed 08 ledgers and results on 118, taken from the saved records, and of the local records themselves.  usage: make_digests.py OUT"""
import hashlib, re, sys
from pathlib import Path
T5 = Path('D:/Codex/2026-10-23/task-5')
R = T5 / 'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records'
X = T5 / 'cl1332_mtr_nuplan_118/exec'
t = (R / 's08_after_final_01.txt').read_text(encoding='utf-8')
one = lambda rx: re.findall(rx, t, re.M)
out = ['# on 118, read back in s08_after_final_01.txt']
for job in ('prod_formal_s08', 'prod_certificate_s08'):
    l, = [x for x in t.split('\n') if x.startswith('RESULT ') and '"job": "%s"' % job in x]
    for k in ('ledger_jsonl_sha256', 'header_sha256', 'job_sha256', 'program_sha256'):
        out.append('%s  %s %s' % (re.search('"%s": "([0-9a-f]{64})"' % k, l).group(1), job, k))
ck = set(one(r'^READBACK PASS .*"checkpoint_sha256": "([0-9a-f]{64})"'))
assert len(ck) == 1
out.append(ck.pop() + '  checkpoint of seed 20261008, epoch 40')
for a, b in one(r'^([0-9a-f]{64})  (\S+)$'):
    out.append('%s  %s' % (a, b if b.startswith('/') else 'prod_r1/' + (b[3:] if b.startswith('../') else 'cause_full_s08/' + b)))
out.append('# local records')
for p in (R / 's08_after_final_01.txt', R / 's08_after_recount_01.txt', R / 'score_gates_lookc_after08_end_26215723.txt', R / 'score_gates_lookc_cert08_after_26141049.txt',
          X / 'score_gates/remote/read_after08_full.sh', X / 'score_gates/remote/recount_after08.sh', X / 's08_release/final/set/SUMS.txt'):
    out.append('%s  %s' % (hashlib.sha256(p.read_bytes()).hexdigest(), 'T5/' + p.relative_to(T5).as_posix()))
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print(len(out), 'lines')
