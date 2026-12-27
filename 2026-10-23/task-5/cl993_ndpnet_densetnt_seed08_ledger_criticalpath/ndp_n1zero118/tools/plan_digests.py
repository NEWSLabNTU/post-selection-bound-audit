"""Records the digests of the plan and the programs before a run. Usage: plan_digests.py <new file name>"""
import hashlib, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; F = ['ACCEPTANCE_PLAN_CL1187_NDP07_N1.md', *(f'code/{n}' for n in ('n0_ledger_r5.py', 'check_ndp.py', 'run_ndp.py', 'nas_store.py', 'total_ndp.py', 'ndp_job.sh')), 'lists/SHARDS.json']
s = f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n' + ''.join(f'{hashlib.sha256((H / f).read_bytes()).hexdigest()}  {f}\n' for f in F); (H / sys.argv[1]).open('x', newline='\n').write(s); print(s)
