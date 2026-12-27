"""PC-only verification of code identities before any runtime credentials or study I/O."""
from pathlib import Path
from types import SimpleNamespace as NS
import os,sys,json,hashlib
for name in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS","NUMEXPR_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[name]="1"
os.environ['CUDA_VISIBLE_DEVICES']=''
code=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(code))
import site_entry as host,site_custody as custody
import admission,bridge,parent,first_bucket as first
sha=custody.sha
pins=[sha((code/k).read_bytes()) for k in ('first_bucket.py','s5_buckets_pc.py','retained107/FILES.sha256')]
assert [parent.FIRST,first.BUCKETS,first.READER]==pins
manifest=sha((code/'FILES.json').read_bytes())
files=custody.inventory(code,manifest,pins)
assert len(files)==98
source=custody.checked(code/'s5_source_pins.json',custody.SOURCE)
assert len(custody.inputs(source))==10
pinsrc=custody.parse(source)
assert sha((code/host.ENTRY/'train_refs.json').read_bytes())==pinsrc['support']['train_sha']
# No root, order or site verification is delegated to this stub. These values are metadata only.
dummy='0'*64
fingerprint=host.first_pin(code,dummy)
assert fingerprint=='2b27982a348f51adf565c3642ceee20d028e1ad333bb04dd073483265d0c0e66'
info=NS(context=dummy,first_pin=fingerprint,worker_bytes=20*2**30)
from unittest.mock import patch
assert sys.platform=='win32'
with patch.object(host,'check_handles') as linux_only:
    bundle=host.Bundle(NS(root=code.parent),info,1,0,files)
    linux_only.assert_called_once_with()
print('PC only. Linux descriptor inspection mocked. No platform_guard, isolation or scheduling.')
assert not bundle.opened and bundle.main.r.cl298_core.RSS_LIMIT_GB==20
assert bundle.main.code()==bundle.reader_code
all_ids=set()
for j in parent.ORDER:
    x=bridge.Domain(info,j,0,bundle)
    assert not x.active and x.cpu==0
    assert all(cfg['scope']=='E9' and 'fixed_output' not in cfg and cfg['code']==bundle.reader_code
               and cfg['training_status']=={str(s):'pending_control' for s in host.SEEDS}
               and cfg['plant']['group'][0]==j and cfg['plant']['grant'] is False
               for cfg in x.configs.values())
    all_ids.update(x.configs)
assert len(all_ids)==107 and not bundle.opened
print('PC metadata, 98 files, 63 reader members, 10 names, 20 partitions, 107 distinct configs')
print('manifest',manifest,'PC-only fingerprint',fingerprint)
assert 'host5' not in sys.modules and 'prior_a01' not in sys.modules
assert not sys.modules['torch'].cuda.is_initialized()
for bad in ([*pins[:-1],'0'*64],[pins[0],pins[1],'1'*64]):
    try: custody.inventory(code,manifest,bad)
    except ValueError: pass
    else: raise AssertionError('mixed pins')
try: bridge.Domain(NS(context=dummy,first_pin='1'*64,worker_bytes=info.worker_bytes),1,0,bundle)
except ValueError: pass
else: raise AssertionError('foreign first group')
print('PC code and context PASS, 3 conflicts rejected, no site or research input')
