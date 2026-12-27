"""Own tooling checks for CL1017-12 (r4). Usage: <python> -B test_s08_r4.py <out (new)>
1) Git bash -n (absolute Git bash path) on launch08_04.sh and write_rate1h08.sh; ast of their python heredocs, of
   wait08_r3.py and rate1h08.py;
2) launch08_04.sh: no 'assert not blocked', free-memory assertion kept, threshold = THRESHOLD_CORUN_01 = wait08_r3;
3) wait08_r3.decide on synthetic polls (must-pass / single-field must-fail) and on the real 133 poll of 23:25;
4) rate1h08: the 07 solo basis reproduces the stored 58.96 rows/s line; the real poll parses to its three processes;
   the document has exactly the five fields; arithmetic on synthetic points; a missing boundary raises.
"""
import ast, datetime, re, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / 'tools'))
import wait08_r3, rate1h08  # noqa: E402

GIT_BASH = Path(r'C:\Program Files\Git\usr\bin\bash.exe')
assert GIT_BASH.is_file() and 'system32' not in str(GIT_BASH).lower()
res = []


def rec(name, good, detail=''):
    res.append((good, f'{"PASS" if good else "FAIL"} {name} {detail}'.rstrip()))


for s in ('launch08_04.sh', 'write_rate1h08.sh'):
    p = D / 'scripts_r2' / s
    r = subprocess.run([str(GIT_BASH), '-n', p.as_posix()], capture_output=True, text=True)
    rec(f'bash -n {s}', r.returncode == 0, r.stderr.strip())
    ast.parse(re.search(r"<<'PY'\n(.*?)\nPY\n", p.read_text(encoding='utf-8'), re.S).group(1)); rec(f'ast {s} heredoc', True)
for s in ('wait08_r3.py', 'rate1h08.py'):
    ast.parse((D / 'tools' / s).read_text(encoding='utf-8')); rec(f'ast {s}', True)
launch = (D / 'scripts_r2/launch08_04.sh').read_text(encoding='utf-8')
rec('launch08_04 has no own-account block', 'assert not blocked' not in launch and 'own_or_unknown' in launch)
rec('launch08_04 keeps the free-memory assertion', launch.count('assert free_mib >= THRESHOLD_FREE_MIB') == 1)
tl = int(re.search(r'^THRESHOLD_FREE_MIB = (\d+)', launch, re.M).group(1))
tf = int(re.search(r'^THRESHOLD_FREE_MIB (\d+) = ', (D / 'corun/THRESHOLD_CORUN_01.txt').read_text(encoding='utf-8'), re.M).group(1))
rec('threshold launch = file = waiter', tl == tf == wait08_r3.THRESHOLD_FREE_MIB, f'{tl} {tf} {wait08_r3.THRESHOLD_FREE_MIB}')

TEA = ('APP pid=11 uid=1005 user=teacup1117 mem=7038MiB gpu=G name= /var/tmp/teacup1117_carla0916/CarlaUE4',
       'APP pid=12 uid=1005 user=teacup1117 mem=8582MiB gpu=G name= /home/teacup1117/deepsight_work/venv/bin/python')
MTR = 'APP pid=13 uid=1000 user=thsxw mem=1018MiB gpu=G name= /mnt/p5plus/thsxw/mtr/env/bin/python'


def poll(free='15000', apps=TEA, self_uid='1000', block=True):
    lines = ['GPU line', 'NOW x'] + ([f'SELF_UID {self_uid}'] if self_uid else []) + ([f'FREE_MIB {free}'] if free else [])
    lines += (['APPS_BEGIN', *apps, 'APPS_END'] if block else []) + ['OWN_MTR_PROCS 0', 'AVAIL_ROOT 1', 'AVAIL_P5PLUS 1']
    return '\n'.join(lines) + '\n'


T = wait08_r3.THRESHOLD_FREE_MIB
cases = [('other accounts only', poll(), True),
         ('this account (MTR) on the card, free 15000', poll(apps=TEA + (MTR,)), True),
         ('owner unreadable, free 15000', poll(apps=('APP pid=14 uid=UNKNOWN user=UNKNOWN mem=500MiB gpu=G name=x',)), True),
         ('free at the threshold, MTR on the card', poll(free=str(T), apps=(MTR,)), True),
         ('free one below the threshold, MTR on the card', poll(free=str(T - 1), apps=(MTR,)), False),
         ('unparsed app line', poll(apps=('garbage',)), False),
         ('FREE_MIB missing', poll(free=None), False),
         ('SELF_UID missing', poll(self_uid=None), False),
         ('apps block missing', poll(block=False), False)]
for name, text, want in cases:
    ok, reasons = wait08_r3.decide(text)
    rec(f'decide: {name}', ok == want, f'ok={ok} reasons={reasons}')
real = (D.parent / 'n0_entry/records/poll133_08_r2_01.txt').read_text(encoding='utf-8')
real_body = real.split('--- remote output ---\n', 1)[1].split('--- end ---', 1)[0]
ok, reasons = wait08_r3.decide(real_body)
rec('decide on the real 133 poll of 23:25 (MTR on the card, free 14410)', ok, f'ok={ok} reasons={reasons}')

solo, basis = rate1h08.solo_basis()
rec('07 solo basis reproduces the stored line', f'{solo:.2f}' == '58.96', f'{solo!r} {basis["stored_line"]}')
procs = rate1h08.gpu_processes(real_body)
rec('real poll parses to three processes', [(p['user'], p['used_mib']) for p in procs] ==
    [('thsxw', 1018), ('teacup1117', 7136), ('teacup1117', 9424)], str([(p['pid'], p['user'], p['used_mib']) for p in procs]))
t0 = datetime.datetime.fromisoformat('2026-12-13T02:00:00+08:00')
p1, p2 = (t0, 1000, 4), (t0 + datetime.timedelta(seconds=3600), 1000 + 36000, 100)
doc = rate1h08.build(p1, p2, solo, procs)
rec('document has exactly the five fields', sorted(doc) == ['gpu_processes', 'ratio', 'rows_per_s', 'solo_rows_per_s', 'time'], str(sorted(doc)))
rec('rate arithmetic 36000 rows / 3600 s', doc['rows_per_s'] == 10.0 and doc['ratio'] == round(10 / solo, 4), f'{doc["rows_per_s"]} {doc["ratio"]}')
try:
    rate1h08.boundary({'ledgers': {'20261008': {'boundary': None}}}, 20261008); rec('missing boundary raises', False)
except LookupError:
    rec('missing boundary raises', True)
res.append((True, 'RESULT ' + ('PASS' if all(g for g, _ in res) else 'FAIL')))
body = '\n'.join(x for _, x in res) + '\n'
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
