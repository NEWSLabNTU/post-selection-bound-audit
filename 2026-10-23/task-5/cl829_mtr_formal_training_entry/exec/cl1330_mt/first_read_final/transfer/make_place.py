"""Writes the two scripts that place and start the transfer. Every file is checked by digest on the host before anything starts."""
import base64
from hashlib import sha256
from pathlib import Path
X = Path(__file__).resolve().parent
PLAN = 'PLAN_TRANSFER_r1.json'


def files(names):
    out = []
    for n in names:
        b = (X / n).read_bytes()
        out.append("base64 -d > %s <<'END'\n%s\nEND\ntest \"$(sha256sum < %s | cut -c1-64)\" = %s\n" % (n, base64.encodebytes(b).decode().strip(), n, sha256(b).hexdigest()))
    return ''.join(out)


a = """nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
date -Is; test "$(hostname)" = newslab-server133; df -B1G --output=avail,target /var/tmp /home/thsxw/labdrive_home
mountpoint /home/thsxw/labdrive_home
test ! -e /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223
D=/var/tmp/thsxw_mtr_cl1341_pull_20261223; mkdir $D; cd $D
""" + files(["pull133.py", PLAN]) + """
tmux -L cl1341pull new-session -d -s pull "cd $D && nice -n 19 python3 -u -IB pull133.py $D/%s 2>&1 | tee -a $D/pull.log"
sleep 25; cat pull.log; tmux -L cl1341pull list-panes -t pull -F '#{pane_pid} #{pane_dead}'
ls /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/cl1341_ledgers_139_to_241_20261223/markers; uptime; date -Is
""" % PLAN
(X / 't03_place133.sh').write_text(a, 'utf-8', newline='\n')
b = """nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
set -eu
umask 077
date -Is; test "$(hostname)" = newslab-server-241; df -B1G --output=avail,target /home/thsxw
mountpoint /home/thsxw/labdrive_home
ps -u thsxw -o pid=,etimes=,cputimes=,args= | grep -a -E 'p01/code/entry5|T1-REHEARSAL-r01/t1/' | grep -v grep | cut -c1-32
D=/home/thsxw/cl1341_transfer_code; mkdir $D; cd $D
""" + files(['receive241.py', PLAN]) + """PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
tmux -L cl1341recv new-session -d -s recv "cd $D && nice -n 19 ionice -c 2 -n 7 $PY -u -IB receive241.py $D/%s 2>&1 | tee -a $D/receive.log"
sleep 20; cat receive.log; tmux -L cl1341recv list-panes -t recv -F '#{pane_pid} #{pane_dead}'; ls -la /home/thsxw/cl1341_mtr_ledgers_from139_20261223; uptime; date -Is
""" % PLAN
(X / 't04_place241.sh').write_text(b, 'utf-8', newline='\n')
