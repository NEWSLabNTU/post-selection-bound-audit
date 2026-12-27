"""Own tooling test of check_readback08_root_02.py. Usage: python -B test_check_readback08_root_02.py <out (new)> <work dir (new)>
Builds an 08 readback record from the stored 07 one (dense07_concurrency/records/server_11_readback07.txt, last JSON line)
with the 08 seed, the root-partition checkpoint path, the entry_s08 adapter digest and a stand-in weight digest:
it must PASS. Three single-field violations must FAIL: old /mnt/p5plus checkpoint path; the 07 adapter digest; another weight digest.
"""
import copy, hashlib, json, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
out, work = Path(sys.argv[1]), Path(sys.argv[2])
work.mkdir()
lines = (D.parent / 'dense07_concurrency/records/server_11_readback07.txt').read_text(encoding='utf-8', errors='replace').splitlines()
base = json.loads([x for x in lines if x.startswith('{')][-1])
adapter08 = hashlib.sha256((D / 'entry_s08/predict_ledger_133.py').read_bytes()).hexdigest()
good = copy.deepcopy(base)
good['seed'] = 20261008
good['metadata'].update(seed=20261008, checkpoint='/var/tmp/thsxw_dense08_root_20261211/checkpoints/densetnt/20261008/last.pt',
                        adapter_sha256=adapter08, checkpoint_sha256='a' * 64)
src = work / 'weight_source.json'
src.write_text(json.dumps({'checkpoint_sha256': 'a' * 64}), encoding='utf-8')
cases = [('good', good, 0)]
for name, field, value in [('old p5plus checkpoint path', 'checkpoint', '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/checkpoints/densetnt/20261008/last.pt'),
                           ('07 adapter digest', 'adapter_sha256', base['metadata']['adapter_sha256']),
                           ('other weight digest', 'checkpoint_sha256', 'b' * 64)]:
    bad = copy.deepcopy(good); bad['metadata'][field] = value
    cases.append((name, bad, 1))
res = []
for i, (name, rec, want) in enumerate(cases):
    p = work / f'case{i}.txt'
    p.write_text('header line\n' + json.dumps(rec) + '\n', encoding='utf-8')
    r = subprocess.run([sys.executable, '-B', str(D / 'tools/check_readback08_root_02.py'), str(p), '20261008', str(src)],
                       capture_output=True, text=True)
    fails = [x for x in r.stdout.splitlines() if x.startswith('FAIL')]
    res.append(f'{"PASS" if r.returncode == want else "FAIL"} case {name}: exit {r.returncode} wanted {want}; failing checks {fails}')
res.append(f'07 record adapter {base["metadata"]["adapter_sha256"]}; entry_s08 adapter {adapter08}')
res.append('RESULT ' + ('PASS' if all(x.startswith('PASS') for x in res[:len(cases)]) else 'FAIL'))
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(res) + '\n')
print('\n'.join(res))
