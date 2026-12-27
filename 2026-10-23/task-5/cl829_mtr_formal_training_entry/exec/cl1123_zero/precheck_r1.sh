set -u
# Read-only, on 139 and 133 (CL1123, CL1124, CL1132, CL1133): free space, the folder names of the three dispatches must not exist yet, processors and
# memory, the installed runtime folders of the three seeds and their zero checks (receipt digests), the main certificates on this host, tmux windows.
# 32 formal reference shards per seed are repacked in memory with this host's python: the digests must be the ledger's (the check of arm V rests on it).
echo "PRECHECK_START $(date -Iseconds) $(hostname)"
N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; H=133; W=/var/tmp; [ -d /mnt/wd/thsxw ] && { H=139; W=/mnt/wd/thsxw; }
df -B1 --output=avail,size,target $W | tail -n 1; timeout 20 df -B1 --output=avail,size,target $N | tail -n 1
echo "CPU $(nproc) load $(cut -d' ' -f1-3 /proc/loadavg) mem_avail_kb $(awk '/MemAvailable/{print $2}' /proc/meminfo)"
nvidia-smi --query-gpu=index,uuid,name,memory.used,memory.free,utilization.gpu --format=csv,noheader
for s in 06 07 08; do for k in noise_zero order ordercert; do [ -e $N/s${s}_${k}_20261214 ] && echo "EXISTS $N/s${s}_${k}_20261214"; done
  for k in zero order ordercert; do [ -e /mnt/wd/thsxw/thsxw_mtr_womd${s}_139_${k}_20261214 ] && echo "EXISTS 139 ${s} $k"; done; done; echo "NAMES_CHECKED"
for s in 06 07 08; do D=$W/thsxw_mtr_womd${s}_${H}_curves_20261212; cd $D || { echo "NO_FOLDER $D"; continue; }
  echo "RUNTIME $s $D $(ls | tr '\n' ' ')"; (cd tools && sha256sum noise_curve.py noise_reg.py noise_share.py zero_n2_s*.py zero_reg.py 2>/dev/null | awk -v s=$s '{print "TOOL",s,$2,$1}')
  for r in zero_reg_01 zero_curve_01; do f=$r/ZERO_N2_RESULT.json; [ -f $f ] && echo "ZERO $s $r $(sha256sum < $f | cut -d' ' -f1) $(stat -c %y $f | cut -c1-19) $(grep '^ZERO_N2_COMPLETE' $r.log | cut -c1-420)"; done
  CURVE_SEED=$s nice -n 19 runtime/bin/python -I -B - "$D" <<'PYEOF'
import hashlib, io, json, os, sys, time
import numpy as np
from pathlib import Path
D = Path(sys.argv[1]); picks = json.loads((D / 'ZERO_N2_WINDOWS_32.json').read_text())['windows']; same = 0
for p in picks:
    raw = (D / 'ref_formal' / p['file']).read_bytes()
    with np.load(io.BytesIO(raw)) as x:
        a = {k: x[k] for k in x.files}
    buf = io.BytesIO(); np.savez(buf, **a); same += hashlib.sha256(buf.getvalue()).hexdigest() == p['sha256'] == hashlib.sha256(raw).hexdigest()
items = json.loads((D / 'full_inputs/INPUT.json').read_text())['windows']
nv = [sum(v is not None for v in i['meta']['slot_ids']) for i in items]
print('REPACK', os.environ['CURVE_SEED'], 'numpy', np.__version__, 'python', sys.version.split()[0], 'equal', same, 'of', len(picks))
print('ORDER_ROWS', os.environ['CURVE_SEED'], 'windows', len(nv), 'rows', sum(v - 1 for v in nv), 'last_slot_rows', sum(v > 1 for v in nv), 'windows_without', sum(v == 1 for v in nv))
t = max((os.lstat(os.path.join(d, f)).st_mtime, os.path.join(d, f)) for top in ('runtime', 'shared') for d, _, fs in os.walk(D / top) for f in fs if not f.endswith('.pyc'))
print('NEWEST_ENV_FILE', os.environ['CURVE_SEED'], time.strftime('%Y-%m-%dT%H:%M:%S', time.localtime(t[0])), t[1])
PYEOF
done
for C in /var/tmp/thsxw_mtr_womd07_139_20261210/production/certificate /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate /var/tmp/thsxw_mtr_womd08_139_20261212/production/certificate_A /var/tmp/thsxw_mtr_womd08_133_20261212/production/certificate_B; do
  [ -d $C ] && echo "CERT $C $(ls $C | tr '\n' ' ') $(sha256sum < $C/HEADER.json | cut -d' ' -f1)"; done
[ $H = 133 ] && { ls -d $N/s06_133_middle_stage_20261210/computed/*/ | head -20; ls $N/s06_133_middle_stage_20261210/computed/w0719-1527 | head -5; ls -d $N/*/ | tr '\n' ' '; echo; }
[ $H = 139 ] && { ls $N | head -3 > /dev/null && echo "NAS_READABLE_ON_139"; }
tmux list-windows -a -F '#S:#W' | tr '\n' ' '; echo; echo "PRECHECK_END $(date -Iseconds)"
