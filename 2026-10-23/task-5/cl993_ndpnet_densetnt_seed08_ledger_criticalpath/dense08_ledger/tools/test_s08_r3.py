"""Own tooling checks for CL1017-11 (r3). Usage: <python> -B test_s08_r3.py <out (new)>
1) Git bash -n on scripts_r2/launch08_03.sh and scripts_r2/poll133_08_r2.sh (absolute Git bash path, never System32);
2) ast.parse of the launch08_03.sh python heredoc and of tools/wait08_r2.py;
3) THRESHOLD_FREE_MIB in launch08_03.sh equals corun/THRESHOLD_CORUN_01.txt and wait08_r2.THRESHOLD_FREE_MIB;
4) wait08_r2.decide on synthetic poll outputs: must-pass and single-field must-fail cases, including the boundary.
"""
import ast, re, subprocess, sys
from pathlib import Path

D = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(D / 'tools'))
import wait08_r2  # noqa: E402

GIT_BASH = Path(r'C:\Program Files\Git\usr\bin\bash.exe')
assert GIT_BASH.is_file() and 'system32' not in str(GIT_BASH).lower()
res = []


def rec(name, good, detail=''):
    res.append((good, f'{"PASS" if good else "FAIL"} {name} {detail}'.rstrip()))


for s in ('launch08_03.sh', 'poll133_08_r2.sh'):
    r = subprocess.run([str(GIT_BASH), '-n', (D / 'scripts_r2' / s).as_posix()], capture_output=True, text=True)
    rec(f'bash -n {s}', r.returncode == 0, r.stderr.strip())
launch = (D / 'scripts_r2/launch08_03.sh').read_text(encoding='utf-8')
ast.parse(re.search(r"<<'PY'\n(.*?)\nPY\n", launch, re.S).group(1)); rec('ast launch08_03 heredoc', True)
ast.parse((D / 'tools/wait08_r2.py').read_text(encoding='utf-8')); rec('ast wait08_r2.py', True)
tl = int(re.search(r'^THRESHOLD_FREE_MIB = (\d+)', launch, re.M).group(1))
tf = int(re.search(r'^THRESHOLD_FREE_MIB (\d+) = ', (D / 'corun/THRESHOLD_CORUN_01.txt').read_text(encoding='utf-8'), re.M).group(1))
rec('threshold launch = file = waiter', tl == tf == wait08_r2.THRESHOLD_FREE_MIB, f'{tl} {tf} {wait08_r2.THRESHOLD_FREE_MIB}')


def poll(free='15000', apps=('APP pid=11 uid=1005 user=teacup1117 mem=7038 gpu=G name=/var/tmp/teacup1117_carla0916/CarlaUE4',
                             'APP pid=12 uid=1005 user=teacup1117 mem=8582 gpu=G name=/home/teacup1117/deepsight_work/venv/bin/python'),
         self_uid='1000', block=True):
    lines = ['GPU line', 'NOW x']
    if self_uid is not None:
        lines.append(f'SELF_UID {self_uid}')
    if free is not None:
        lines.append(f'FREE_MIB {free}')
    if block:
        lines += ['APPS_BEGIN', *apps, 'APPS_END']
    lines += ['OWN_MTR_PROCS 0', 'AVAIL_ROOT 1', 'AVAIL_P5PLUS 1']
    return '\n'.join(lines) + '\n'


T = wait08_r2.THRESHOLD_FREE_MIB
cases = [('other accounts only, free 15000', poll(), True),
         ('empty card', poll(apps=()), True),
         ('free at the threshold', poll(free=str(T)), True),
         ('free one below the threshold', poll(free=str(T - 1)), False),
         ('this account on the card', poll(apps=('APP pid=13 uid=1000 user=thsxw mem=1018 gpu=G name=/mnt/p5plus/thsxw/mtr/env/bin/python',)), False),
         ('owner unreadable', poll(apps=('APP pid=14 uid=UNKNOWN user=UNKNOWN mem=500 gpu=G name=x',)), False),
         ('unparsed app line', poll(apps=('garbage',)), False),
         ('FREE_MIB missing', poll(free=None), False),
         ('SELF_UID missing', poll(self_uid=None), False),
         ('apps block missing', poll(block=False), False)]
for name, text, want in cases:
    ok, reasons = wait08_r2.decide(text)
    rec(f'decide: {name}', ok == want, f'ok={ok} reasons={reasons}')
res.append((True, 'RESULT ' + ('PASS' if all(g for g, _ in res) else 'FAIL')))
body = '\n'.join(x for _, x in res) + '\n'
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(body)
print(body, end='')
