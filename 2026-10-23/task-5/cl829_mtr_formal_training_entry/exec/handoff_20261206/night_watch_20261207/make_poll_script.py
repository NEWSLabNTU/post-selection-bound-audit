"""Write the read-only 241 poll script for one seed-06 attempt (night watch, 2026-12-07).

usage: python -I -S -B make_poll_script.py ATTEMPT_NUMBER     (e.g. 12)
Writes poll_s06_a00NN.sh next to this file (exclusive create) and prints its SHA-256.
The script reads only: serial/child launch and exit records, /proc start ticks, the last step-log line, the last
RUN_LINEAGE row and one nvidia-smi line. It writes nothing on 241 and sends no signal.
"""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

TEMPLATE = r"""set -u
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
/usr/bin/python3 -I -S -B - <<'CL829_POLL'
import json,time
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241');work=root/'frWORK';attempt='cl829-mtr-womd-s20261006-aATTEMPT'
def read(p):
    try:return json.loads(p.read_bytes()) if p.is_file() else None
    except Exception as e:return {'unreadable':repr(e)}
def alive(r):
    if not r or 'pid' not in r or 'start_ticks' not in r:return None
    try:
        f=(Path('/proc')/str(r['pid'])/'stat').read_text().rsplit(')',1)[1].split()
        return f[19]==str(r['start_ticks'])
    except (OSError,IndexError):return False
def lastrow(p):
    with p.open('rb') as f:f.seek(max(0,p.stat().st_size-16384));lines=f.read().splitlines()
    for raw in reversed(lines):
        try:return json.loads(raw)
        except ValueError:continue
    return {}
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'attempt':attempt,'work':str(work)}
serial=read(work/'serial_launch.json');child=read(work/'s20261006/launch.json')
out['serial_launch_present']=serial is not None;out['child06_launch_present']=child is not None
out['serial_exit']=read(work/'serial_exit.json');out['child06_exit']=read(work/'s20261006/exit.json')
out['driver_alive']=alive(serial);out['child06_alive']=alive(child)
out['s07_launched']=(work/'s20261007/launch.json').is_file()
runs=list((root/'runs'/attempt/'runs').glob('*/step_log_rank0.jsonl'))
out['step_logs']=len(runs)
if len(runs)==1:
    last=lastrow(runs[0])
    out['last_step']={k:last.get(k) for k in ('epoch','batch_idx','global_step')};out['step_age_s']=int(time.time()-runs[0].stat().st_mtime)
lin=root/'runs'/attempt/'RUN_LINEAGE.jsonl'
if lin.is_file():
    last=lastrow(lin);out['lineage_last']={k:last.get(k) for k in ('kind','epoch','global_step')}
print('CL829_POLL',json.dumps(out,sort_keys=True,default=str),flush=True)
CL829_POLL
echo CL829_POLL_END
"""


def main():
    n = int(sys.argv[1])
    text = TEMPLATE.replace('frWORK', 'fr%d' % n).replace('aATTEMPT', 'a%04d' % n)
    out = HERE / ('poll_s06_a%04d.sh' % n)
    with out.open('xb') as handle:
        handle.write(text.encode('utf-8'))
    print(hashlib.sha256(text.encode('utf-8')).hexdigest(), out.name)


if __name__ == '__main__':
    main()
