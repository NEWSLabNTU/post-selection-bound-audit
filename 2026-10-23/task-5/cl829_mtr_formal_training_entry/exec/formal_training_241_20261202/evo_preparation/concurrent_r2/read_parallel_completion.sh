set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_COMPLETION'
import base64,hashlib,json,os,shutil
from datetime import datetime,timezone
from pathlib import Path
ctl=Path('/home/thsxw/mtr_formal_241/evo_switch_20261202')
def read(name):return json.loads((ctl/name).read_bytes())
manifest=read('MTR_INPUT_COPY_MANIFEST.json')
receipt=read('MTR_INPUT_COPY_RECEIPT.json')
state=read('io_parallel_r2_exit.json')
wrapper=read('io_parallel_r2_wrapper_exit.json')
assert state['state']=='finished' and state['verified_files']==200 and not state['errors']
assert wrapper['exit_code']==0
assert receipt['manifest_sha256']==hashlib.sha256((ctl/'MTR_INPUT_COPY_MANIFEST.json').read_bytes()).hexdigest()
expected={row['destination']:(row['bytes'],row['expected_sha256']) for row in manifest['files']}
actual={row['path']:(row['bytes'],row['sha256']) for row in receipt['files']}
assert len(actual)==len(receipt['files'])==len(expected)==200 and actual==expected
assert sum(row['bytes'] for row in receipt['files'])==receipt['total_bytes']==207710120718
assert receipt['source_files_retained'] is True
for row in manifest['files']:
    target=Path(row['destination'])
    assert target.is_file() and not target.is_symlink() and target.stat().st_size==row['bytes']
    assert Path(row['source']).is_file() and Path(row['source']).stat().st_size==row['bytes']
    assert not Path(str(target)+'.part').exists()
links={}
for name,source in (('reloc_data','/mnt/evo/thsxw/unitraj_av2_v1/data'),('reloc_womd_train','/mnt/evo/thsxw/womd_train')):
    ledger=read(name+'/reloc_ledger.json')
    assert ledger['moved']==source and Path(source).is_symlink()
    assert os.readlink(source)==ledger['to'] and Path(source).resolve(strict=True)==Path(ledger['to'])
    assert not Path(source+'.cl829_moving_20261202').exists()
    assert hashlib.sha256((ctl/name/'reloc_manifest.json').read_bytes()).hexdigest()==ledger['manifest_sha256']
    links[source]=os.readlink(source)
cache=Path('/mnt/evo/thsxw/womd_train/cache_v2')
assert cache.is_symlink() and os.readlink(cache)=='/home/thsxw/cl417_evo_relocated/womd_train/cache_v2'
names=['io_parallel_r2_launch.json','io_parallel_r2_wrapper_launch.json','io_parallel_r2_exit.json','io_parallel_r2_wrapper_exit.json','MTR_INPUT_COPY_RECEIPT.json','MTR_INPUT_RESERVATIONS_R2.json','reloc_data/reloc_ledger.json','reloc_womd_train/reloc_ledger.json']
bundle={}
for name in names:
    raw=(ctl/name).read_bytes()
    bundle[name]={'path':str(ctl/name),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'base64':base64.b64encode(raw).decode('ascii')}
print('CL829_COMPLETION_BUNDLE',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'files':bundle,'verified_receipt_rows':200,'total_bytes':receipt['total_bytes'],'old_path_links':links,'cache_link':os.readlink(cache),'evo_free_bytes':shutil.disk_usage('/mnt/evo').free,'home_free_bytes':shutil.disk_usage('/home/thsxw').free},sort_keys=True))
CL829_COMPLETION
