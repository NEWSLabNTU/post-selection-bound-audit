"""PC only. Writes stagecmp241_01.sh: one-fifth size synthetic first group on 241, stage timing only, one core.
  treeO = the tree a02 really ran (numeric_a02_r2) with two files of CL1327 (capture19: the network trainings left out,
          and stage marks; series19: stage marks). Every other file is a02's own, including the old refit19 and fixed19.
  treeN = the a03 build r2, unchanged.
Both get the same size literals (as k6sim/mkprobe.py) and the same runner, interpreter and environment as a02's worker.
Synthetic rows only. usage: python -I -B make_stagecmp241_01.py <T5>"""
import base64, hashlib, io, re, sys, tarfile, zlib
from pathlib import Path
T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
N, NE, SUML, SUMN = 1172, 650, 19444, 7832
ROWS = NE * 63 + 31 * SUML + (N - NE) + 2 * SUMN
size = {'5858': str(N), '3299254': str(ROWS), '3247': str(NE)}


def tree(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}


O = tree(T / 'cl1324_keyan10/dense/numeric_a02_r2')
for n, h in (('k6r3/capture19.py', 'fa7260915feb8f7fb2ba8f370c672ef21a3ef933b93b1e0d4c6c1ac404a5e6dc'),
             ('k6r3/series19.py', '2db37581577595ba56c093c074aca9c1ea4acbb85ae5027d08479ea8f53d3b2f')):
    b = (T / 'cl1327_keyan10/dense' / n).read_bytes()
    assert H(b) == h
    O[n] = b
assert H(O['k6r3/refit19.py']).startswith('e24dafdb') and H(O['k6r3/fixed19.py']).startswith('9e399380')
X = tree(D / 'r2/numeric_a03')
assert H(X['k6r3/refit19.py']).startswith('0bb0052d')
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w:gz', compresslevel=9) as tar:
    for tag, files in (('treeO', O), ('treeN', X)):
        for n, b in files.items():
            if n in ['k6r3/' + k for k in ('targets19.py', 'bank19.py', 'refit19.py', 'fixed19.py', 'series19.py')]:
                s, c = b.decode(), 0
                for old, new in size.items():
                    s, k = re.subn(r'(?<![0-9a-zA-Z_.])' + old + r'(?![0-9a-zA-Z_.])', new, s)
                    c += k
                print(tag, n, 'size literals', c)
                b = s.encode()
            i = tarfile.TarInfo(tag + '/' + n)
            i.size, i.mode = len(b), 0o600
            tar.addfile(i, io.BytesIO(b))
    b = (T / 'cl1329_keyan11/k6sim/k6synth_01.py').read_bytes()
    i = tarfile.TarInfo('k6synth_01.py')
    i.size, i.mode = len(b), 0o600
    tar.addfile(i, io.BytesIO(b))
pay = buf.getvalue()
b32 = base64.b32encode(pay).decode()
lines = '\n'.join(b32[i:i + 120] for i in range(0, len(b32), 120))
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
text = r'''#!/bin/bash
# 241, own folder of research 11, synthetic only: one-fifth size stage timing, one core, low priority, 12 GiB limit.
set -eu
umask 077
D=/home/thsxw/k11_k6_a03/stage_01
date -Is
test ! -e "$D" || { echo "folder exists"; exit 2; }
A=$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo); echo "MemAvailable GiB $A"; test "$A" -ge 36
cat /proc/loadavg
mkdir "$D" "$D/runs"
cd "$D"
base32 -d > pay.tgz <<'PAYLOAD'
%s
PAYLOAD
echo "%s  pay.tgz" | sha256sum -c -
tar -xzf pay.tgz
cat > run.sh <<'RUN'
#!/bin/bash
cd /home/thsxw/k11_k6_a03/stage_01
for job in "N 01" "O 01" "N 02"; do
  set -- $job
  env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME=/home/thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 \
    nice -n 5 %s -I -B k6synth_01.py tree$1 runs/$1_$2.jsonl %d %d %d %d 12 2>&1 | tee runs/$1_$2.term | cut -c1-200
  echo "EXIT ${PIPESTATUS[0]} $1 $2 $(date -Is) $(cat /proc/loadavg)" | tee -a runs/done.txt
done
RUN
chmod u+x run.sh
tmux -S "$D/tmux" new-session -d -s k11_stage_01 -c "$D" "bash $D/run.sh"
sleep 20
tmux -S "$D/tmux" list-panes -F 'pane #{pane_pid} dead=#{pane_dead}'
ps -u "$(id -u)" -o pid=,nlwp=,pcpu=,rss=,etimes=,args= | grep 'k6synth_01.py' | grep -v grep | cut -c1-200
cut -c1-400 runs/N_01.term
date -Is
''' % (lines, H(pay), PY, N, NE, SUML, SUMN)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
hit = ssh_log.DENY.search(text)
assert not hit and not ssh_log.RM.findall(text), ('word filter', hit)
(D / 'stagecmp241_01.sh').open('x', newline='\n', encoding='utf-8').write(text)
print('rows', ROWS, 'payload', len(pay), H(pay), 'script', len(text), H(text.encode()))
