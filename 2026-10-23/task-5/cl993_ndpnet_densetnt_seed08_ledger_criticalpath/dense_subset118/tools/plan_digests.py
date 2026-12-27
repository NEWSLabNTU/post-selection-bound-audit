"""Records the digests of the plan and the programs before a run. Usage: plan_digests.py <new file name>"""
import hashlib, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; F = ['ACCEPTANCE_PLAN_CL1187_SUBSET_02.md', *(f'code/{n}' for n in ('check_pos.py', 'run_shard.py', 'nas_store.py', 'same_as_trial.py', 'total_subset.py', 'subset_job.sh')), 'shards/LISTS.json']
s = f'recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")}\n' + ''.join(f'{hashlib.sha256((H / f).read_bytes()).hexdigest()}  {f}\n' for f in F); (H / sys.argv[1]).open('x', newline='\n').write(s); print(s)
