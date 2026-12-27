"""PC only. Writes probe241_01.sh: one full-size synthetic zero-dose K6 group on 241, timing only.
Same runner (k6synth_01.py) and same sizes as the 118 measurement; tree = the special edition that the
241 rehearsal installed and verified (/home/thsxw/k11_k6_a03/reh_r1/numeric); interpreter and environment
as the a02 worker had them (admin24.outer). No study file, table, label or checkpoint is opened.
usage: python -I -B make_probe241_01.py <T5>
"""
import base64, hashlib, sys
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
src = (T / 'cl1329_keyan11/k6sim/k6synth_01.py').read_bytes()
payload = base64.b32encode(src).decode()
lines = '\n'.join(payload[i:i + 100] for i in range(0, len(payload), 100))
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
text = r'''#!/bin/bash
# 241, own folder of research 11, synthetic only: full-size timing of one zero-dose K6 group
# with the special edition tree (a03 rehearsal build r1). One process. Nothing of a02, HP07 or
# other accounts is read or touched.
set -u
D=/home/thsxw/k11_k6_a03/probe_01
TREE=/home/thsxw/k11_k6_a03/reh_r1/numeric
date +%%Y-%%m-%%dT%%H:%%M:%%S%%z
test ! -e "$D" || { echo "folder exists"; exit 2; }
test -d "$TREE" || { echo "no tree"; exit 2; }
pgrep -u "$(id -u)" -af 'k6synth_01.py' && { echo "a timing process of mine is running"; exit 3; }
grep -E 'MemAvailable' /proc/meminfo
nproc
cat /proc/loadavg
mkdir -p "$D/runs"
cd "$D"
base32 -d > k6synth_01.py <<'PAYLOAD'
%(lines)s
PAYLOAD
echo "%(sha)s  k6synth_01.py" | sha256sum -c -
cat > run_01.sh <<'RUN'
#!/bin/bash
# Runs inside tmux. Output stays on the terminal and is copied to runs/S1_full_241_01.term.
cd /home/thsxw/k11_k6_a03/probe_01
echo "START $(date +%%Y-%%m-%%dT%%H:%%M:%%S%%z) $(cat /proc/loadavg)" | tee runs/start.txt
env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME=/home/thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 \
  %(py)s -I -B k6synth_01.py /home/thsxw/k11_k6_a03/reh_r1/numeric runs/S1_full_241_01.jsonl 5858 3247 97218 39162 46 2>&1 | tee runs/S1_full_241_01.term
echo "EXIT ${PIPESTATUS[0]} $(date +%%Y-%%m-%%dT%%H:%%M:%%S%%z) $(cat /proc/loadavg)" | tee -a runs/S1_full_241_01.term
RUN
chmod u+x run_01.sh
tmux new-session -d -s k11_k6probe_01 -c "$D" "bash $D/run_01.sh"
sleep 15
tmux list-panes -t k11_k6probe_01 -F 'pane #{pane_pid} dead=#{pane_dead}'
pgrep -u "$(id -u)" -af 'k6synth_01.py' | cut -c1-220
ps -u "$(id -u)" -o pid=,nlwp=,pcpu=,rss=,etimes=,args= | grep 'k6synth_01.py' | grep -v grep | cut -c1-160
head -c 700 runs/S1_full_241_01.term
echo
date +%%Y-%%m-%%dT%%H:%%M:%%S%%z
''' % dict(lines=lines, sha=H(src), py=PY)
sys.path.insert(0, str(T / 'cl131_post_seed2_tools/phase_b'))
import ssh_log
hit = ssh_log.DENY.search(text)
assert not hit and not ssh_log.RM.findall(text), ('word filter', hit)
out = D / 'probe241_01.sh'
with out.open('x', newline='\n', encoding='utf-8') as f:
    f.write(text)
print('k6synth_01.py', H(src), len(src))
print('probe241_01.sh', H(text.encode()), len(text))
