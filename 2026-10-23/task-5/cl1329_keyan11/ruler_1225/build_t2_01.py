"""Write l241/t2_01.sh: t2_01.py embedded verbatim as a heredoc, run once over the stored first-read records of the
four WOMD cells (research 11, 2026-12-25).  Read-only on the records.  Writes on 241 only the new 0700 folder
/home/thsxw/cl1329_ruler_1225 with densetnt/t2.json (DenseTNT lines, mode 600), after a free-space check.
New file only.  usage: python -I -B build_t2_01.py"""
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
py = (HERE / 't2_01.py').read_text(encoding='utf-8')
assert 'PYEOF' not in py and '\r' not in py
NDP = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'
DT = '/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1'
AB = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root'
WF = '/home/thsxw/WF-MAIN-CL1313-a01'
W = '/home/thsxw/cl1329_ruler_1225'
sh = f"""# Ruler sheet (note e18a3493) table 2: groups 1-3 from the stored first-read records of NDPNet, AutoBot, Wayformer and
# DenseTNT (WOMD).  No truth, label or annotation.  DenseTNT lines only into {W}/densetnt/t2.json (0700 folder).
# Embedded program: t2_01.py sha256 {hashlib.sha256(py.encode()).hexdigest()}
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
W={W}
AV=$(df -B1 --output=avail /home/thsxw | tail -1 | tr -d ' ')
echo "DF_HOME_AVAIL_BYTES $AV"
if [ "$AV" -lt 50000000000 ]; then echo "STOP df"; exit 3; fi
if [ -e "$W" ]; then echo "STOP exists"; exit 3; fi
mkdir -m 700 "$W" && mkdir -m 700 "$W/densetnt" || {{ echo "STOP mkdir"; exit 3; }}
cd /home/thsxw || exit 3
nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - run \\
  {NDP} {DT} {AB} {WF} "$W/densetnt/t2.json" <<'PYEOF'
{py}PYEOF
echo "RC $?"
stat -c 'DT_STAT %a %U %s' "$W/densetnt/t2.json"
stat -c 'DIR_STAT %a %U' "$W" "$W/densetnt"
date '+DATE %F %T %z'
"""
assert not re.search(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl)\b", sh)
assert not re.search(r"\brm\s", sh)
p = HERE / 'l241' / 't2_01.sh'
with open(p, 'x', encoding='utf-8', newline='\n') as f:
    f.write(sh)
print('WROTE', p.name, hashlib.sha256(p.read_bytes()).hexdigest())
