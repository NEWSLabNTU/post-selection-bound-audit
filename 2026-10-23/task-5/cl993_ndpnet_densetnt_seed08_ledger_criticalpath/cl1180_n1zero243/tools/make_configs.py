"""CL1180: code/config_N1.json and code/config_N2.json for 243 (paths, digests, limits), lists/cpu_small.txt (two small windows). New files only."""
import hashlib, json
from pathlib import Path
H = Path(__file__).resolve().parents[1]; CP = H.parent; sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
J = '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'; A = '/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203'; B = A + '_s08_20261211'; S7 = '/home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210'; R = '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243'
w = {k: v['sha256'] for k, v in json.loads((CP / 'cl1167_ndp_repeat243/code/expected.json').read_text())['ndpnet'].items()}
ck = {'20261006': f'{R}/weights/20261006/epoch32.ckpt', '20261007': f'{R}/weights/20261007/epoch32.ckpt', '20261008': f'{B}/weights/epoch32.ckpt'}
formal = {'20261006': f'{A}/ledger_ndpnet_20261006', '20261007': f'{S7}/ledger_ndpnet_20261007', '20261008': f'{B}/ledger_ndpnet_20261008'}
T = [json.loads(x) for x in (CP.parent / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl').read_text().splitlines()]; n2 = sum(len(r['roster']) + (len(r['roster']) - 1) * len(r['outside']) for r in T); assert n2 == 3150786  # S0, D, R without O
base = dict(job=J, model='ndpnet', gpu='GPU-504f0769-b94e-4232-054b-4e32ae1ebbbb', smi='nvidia-smi', python=f'{A}/venv/bin/python', inputs=f'{A}/native_v1', device='cuda:0', entry_sha256=sha(H / 'code/n0_ledger_r5.py'),
            env=dict(N0_MAIN_ENTRY=f'{A}/entry', N0_SOURCES=f'{A}/sources', PYTHONDONTWRITEBYTECODE='1', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1'),
            need_mib=8000, space=100000000000, space_path='/mnt/disk1', other_starter='start60.py', trial=[1, 2, 3], trial_minutes=30, gain=1.05, poll_s=10, limit_s=21600, oom_pause_s=600, order=[20261006, 20261007, 20261008],
            seeds={s: dict(weight=ck[s], weight_sha256=w[s], s0_file=f'{J}/s0/formal_s0_{s}.npz', formal=formal[s]) for s in w})
rep = [f'{R}/checks/a_{s}.json' for s in w] + [f'{R}/checks/formal_{s}_p{p}.json' for s in ('20261006', '20261008') for p in (1, 2)]
for name, d in (('N1', dict(product='N1', expected_rows=2996460, repeat_log=f'{R}/job.log', repeat_checks=rep)), ('N2', dict(product='N2', expected_rows=n2, repeat_log=f'{J}/job_N1.log', repeat_checks=rep))):
    (H / f'code/config_{name}.json').open('x', newline='\n').write(json.dumps(dict(base, **d), indent=1) + '\n'); print(name, sha(H / f'code/config_{name}.json'))
cost = json.loads((H / 'shards/COST.json').read_text()); small = [x for _, x in sorted((d, x) for x, (d, c) in cost.items() if d > 0)][:2]; (H / 'lists/cpu_small.txt').open('x', newline='\n').write('\n'.join(small) + '\n'); print([(x, cost[x]) for x in small])
