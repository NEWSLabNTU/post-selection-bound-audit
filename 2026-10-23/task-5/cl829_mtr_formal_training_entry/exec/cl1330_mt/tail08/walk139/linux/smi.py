"""Test only. Answers for the synthetic host; the card of 139 is not asked."""
import sys,os,json
from pathlib import Path
h=json.loads((Path(__file__).resolve().parents[1]/'host.json').read_bytes())
q=next(a for a in sys.argv if a.startswith('--query'))
if q.startswith('--query-compute-apps'):
    # As in the PC version: the worker that asks with gpu_uuid finds itself in the list.
    pids=h['apps']+([os.getppid()] if 'gpu_uuid' in q else [])
    for x in pids:print(', '.join({'pid':str(x),'gpu_uuid':h['uuid'],'used_gpu_memory':'6444'}[f] for f in q.split('=',1)[1].split(',')))
else:
    v={'index':'0','uuid':h['uuid'],'driver_version':h['driver'],'memory.free':h['free'],'utilization.gpu':h['util']}
    print(', '.join(str(v[f]) for f in q.split('=',1)[1].split(',')))
