"""CL v0.51 step B: closing production read-only summary. The collector's own POSTAMBLE summary was refused by
its read-only audit hook (fuser's /dev/null O_RDWR open); data collection itself had completed."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote
def main():
    d=run_remote("RESULT={'purpose':'closing production summary for step B collection'}\n",HERE/'prod_after',timeout=300)
    print(json.dumps({'sha':d['prod_before']['business_sha256'],'counts':d['prod_before']['counts'],'unsettled':[(u['token'],u['state'],u['reserved_bytes'],u['actual_written_bytes']) for u in d['prod_before']['unsettled']],'openers':{k[-40:]:v['pids'] for k,v in d['prod_before']['openers'].items()},'sched_ticks':d['prod_before']['scheduler_893054_ticks']}))
if __name__=='__main__':main()
