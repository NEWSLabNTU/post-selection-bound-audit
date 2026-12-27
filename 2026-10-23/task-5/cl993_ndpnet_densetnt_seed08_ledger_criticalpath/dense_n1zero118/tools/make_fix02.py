"""CL1077 self-repair 1: new dry run, expected list and job files with suffix _02; deploy and launch scripts 02. Nothing is overwritten."""
import base64, hashlib, json
from pathlib import Path
H = Path(__file__).resolve().parents[1]; J = '/home/thsxw/dense_n1zero118_20261213'
def sub(src, pairs):
    t = (H / src).read_bytes().decode()
    for a, b in pairs:
        assert t.count(a) == 1, (src, a, t.count(a)); t = t.replace(a, b)
    return t.encode()
dry = sub('code/dryrun_n1zero.py', [
    ("'code/expected.json').read_text()", "'code/expected_02.json').read_text()"),
    ("check('12-11 N1 zero rows: windows equal to the positive-control list', {w for (w,) in old.execute('SELECT DISTINCT window_id FROM rows')} == set(pc) and len(pc) == 95, True)",
     "held = {w for (w,) in old.execute('SELECT DISTINCT window_id FROM rows')}\n"
     "check('positive-control list: windows, with draws, without draws', [len(pc), sum(draws[w] > 0 for w in pc), sum(draws[w] == 0 for w in pc)], [95, 53, 42])\n"
     "check('12-11 N1 zero rows: windows equal to the listed windows with draws', held == {w for w in pc if draws[w] > 0}, True)")])
job = sub('code/n1zero_job.sh', [('"$J/code/dryrun_n1zero.py"', '"$J/code/dryrun_n1zero_02.py"')])
exp = json.loads((H / 'expected_01.json').read_text())
for k, b in (('code/dryrun_n1zero_02.py', dry), ('code/n1zero_job_02.sh', job)):
    exp['files'][k] = hashlib.sha256(b).hexdigest()
files = {'code/dryrun_n1zero_02.py': dry, 'code/n1zero_job_02.sh': job, 'code/expected_02.json': json.dumps(exp, indent=1).encode()}
smi = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader'
d = f'{smi}\n# CL1077 on 118: three new files for self-repair 1 (dry-run item), nothing overwritten\nset -eu\ncd {J}\n'
for k, b in files.items():
    (H / k).open('xb').write(b)
    d += f"test ! -e {k}; base64 -d > {k} <<'B64'\n" + '\n'.join(base64.encodebytes(b).decode().split()) + '\nB64\n'
d += "sha256sum -c <<'SUMS'\n" + '\n'.join(f'{hashlib.sha256(b).hexdigest()}  {k}' for k, b in files.items()) + '\nSUMS\n'
l = (H / 'scripts/launch118_n1zero_01.sh').read_text(); assert l.count('code/n1zero_job.sh') == 2; l = l.replace('code/n1zero_job.sh', 'code/n1zero_job_02.sh')
for n, t in (('deploy118_n1zero_02.sh', d), ('launch118_n1zero_02.sh', l)):
    (H / 'scripts' / n).open('xb').write(t.encode()); print(hashlib.sha256(t.encode()).hexdigest(), n)
for k, b in files.items():
    print(hashlib.sha256(b).hexdigest(), k)
