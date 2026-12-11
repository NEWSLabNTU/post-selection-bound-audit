"""Fixed test namespace readback: allocated bytes and immutable H5 hashes only."""
import hashlib,json,os
from pathlib import Path
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d26_e2e_a2')
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for c in iter(lambda:f.read(1048576),b''):h.update(c)
    return h.hexdigest()
def alloc(p):
    if not p.exists():return 0
    return p.stat().st_blocks*512+sum(x.stat().st_blocks*512 for x in p.rglob('*')) if p.is_dir() else p.stat().st_blocks*512
status=json.loads((root/'bootstrap/ledger_final.json').read_text())
rows=[]
for r in status['reservations']:
    p=Path(r['output_root']);assert root in p.parents
    rows.append({'token':r['token'],'component':r['component'],'state':r['state'],
      'committed':r['actual_written_bytes'],'observed':alloc(p)})
h5=[]
for bid in ('isolated-tiny-01','isolated-tiny-02'):
    e=json.loads((root/'run'/bid/'e_native_receipt.json').read_text());p=Path(e['h5']['path']);digest=sha(p)
    h5.append({'batch_id':bid,'path':str(p),'sha256':digest,'matches_committed_receipt':digest==e['h5']['sha256']})
processes={}
for name in ('bootstrap/scheduler.launch.json','launcher.receipt.json','launch_evidence/actual_cli.launch.json'):
    r=json.loads((root/name).read_text());stat=Path('/proc')/str(r['pid'])/'stat'
    processes[name]={'pid':r['pid'],'original_start_ticks':r['start_ticks'],'current_exists':stat.exists(),
      'current_start_ticks':int(stat.read_text().rsplit(')',1)[1].split()[19]) if stat.exists() else None}
print(json.dumps({'rows':rows,'h5':h5,'processes':processes,'committed_total':sum(r['committed'] for r in rows),
  'observed_charged_roots_total':sum(r['observed'] for r in rows),'physical_isolation_tree_bytes':alloc(root),
  'current_free_bytes':os.statvfs(root).f_bavail*os.statvfs(root).f_frsize},sort_keys=True))
