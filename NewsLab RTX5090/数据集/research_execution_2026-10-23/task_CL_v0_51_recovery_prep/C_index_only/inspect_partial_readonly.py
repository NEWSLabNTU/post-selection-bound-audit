"""Read-only listing of the cl51 root after the failed first deploy write (no changes)."""
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE.parent))
from common import run_remote
BODY=r'''
ROOT=P/'isolation/cl51_idx_a1'
RESULT={'exists':ROOT.exists(),'entries':[{'path':str(p.relative_to(ROOT)),'kind':'dir' if p.is_dir() else 'file','size':p.stat().st_size,
   'sha256':sha(p) if p.is_file() else None} for p in sorted(ROOT.rglob('*'))] if ROOT.exists() else None,
   'procs_running_run_cl51':[pid for pid in os.listdir('/proc') if pid.isdigit() and 'run_cl51' in (Path('/proc',pid,'cmdline').read_bytes().decode(errors='replace') if Path('/proc',pid,'cmdline').exists() else '')]}
'''
def main():
    d=run_remote(BODY,HERE/'partial_after_failed_deploy',timeout=120)
    print(json.dumps(d['result'],indent=1))
if __name__=='__main__':main()
