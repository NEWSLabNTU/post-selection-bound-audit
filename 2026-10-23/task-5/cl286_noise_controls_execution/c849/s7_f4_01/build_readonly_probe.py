"""Extract unchanged bounded resource functions for a read-only stdin probe."""
from pathlib import Path
import ast,json
R=Path(__file__).resolve().parent;T5=R.parents[2]
code=T5/'cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04'
def functions(path,names):
    source=path.read_text(encoding='utf-8');tree=ast.parse(source)
    return '\n\n'.join(ast.get_source_segment(source,n) for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in names)
process=functions(code/'cl286_truth.py',{'process_identity'})
training=functions(code/'cl286_preflight.py',{'TrainingEpochPause','training_process_present','training_epoch_check'})
resource=json.loads((R/'payload/RESOURCE_CONFIG.json').read_bytes())
prefix='''from pathlib import Path
import datetime,hashlib,json,os,shutil,sys,time,types
import numpy,h5py
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
'''
middle="\nmodule=types.ModuleType('cl286_truth');module.process_identity=process_identity;sys.modules['cl286_truth']=module\n"
tail='''
root=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
print('READONLY_CLOCK '+now(),flush=True)
print('INTERPRETER '+json.dumps(dict(executable=sys.executable,version=sys.version,numpy=numpy.__version__,h5py=h5py.__version__)),flush=True)
assert Path(sys.executable).resolve()==Path(cfg['launch']['python']).resolve()
assert not os.path.lexists(root),'remote root occupied'
free=shutil.disk_usage(root.parent).free
print('CAPACITY '+json.dumps(dict(path=str(root.parent),observed=free,expected_minimum=cfg['free_bytes'])),flush=True)
assert free>=cfg['free_bytes']
assert os.getpriority(os.PRIO_PROCESS,0)==19
assert all(os.environ.get(k)=='1' for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'))
reference=root.parent/'cl558_p2_01'
for role in ['A1','A2','A3']+[p+str(i) for i in range(1,7) for p in ('B','C')]:
    ref=reference/'truth_run_01'/(role+'.result.json')
    value=json.loads(ref.read_bytes());path=Path(value['path']).resolve()
    assert path.is_relative_to(reference.resolve()) and path.is_file()
    assert hashlib.sha256(path.read_bytes()).hexdigest()==value['sha256']
assert (reference/'truth_run_01/REPORT_CL286.md').is_file()
print('TRAINING_WATCH '+json.dumps(training_epoch_check(cfg)),flush=True)
print('READONLY_PRECONDITIONS_PASS',flush=True)
'''
with (R/'remote_readonly_probe.py').open('x',encoding='utf-8') as f:f.write(prefix+process+middle+training+'\ncfg='+repr(resource)+'\n'+tail)
print('built remote_readonly_probe.py; no remote execution')
