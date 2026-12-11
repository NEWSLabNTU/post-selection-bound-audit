"""External entry adaptation only. Candidate production source remains unchanged."""
from pathlib import Path
import base64,hashlib,json,os,sys,time
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'amendment04'))
from p14_common import approval,install_io_guard,enforce_resources
def install():
    starting=False
    if '--transport-op' in sys.argv and sys.argv[sys.argv.index('--transport-op')+1]=='launch':
        request=json.loads(base64.b64decode(sys.argv[sys.argv.index('--request-json')+1]));starting=not request.get('continue',False)
    approval(starting=starting);cfg=json.loads((ROOT/'amendment04/config.json').read_bytes());enforce_resources(cfg);install_io_guard(ROOT)
    os.environ['CL286_CROSS_SCORER']=cfg['paths']['cross_scorer']
    import h5py
    def deny(*a,**k):
        print('P14_DENIED HDF5/H5Truth sentinel',file=sys.stderr,flush=True);raise AssertionError('P14 real HDF5/H5Truth forbidden')
    h5py.File=deny
    import cl286_truth as T
    sys.path.insert(0,cfg['paths']['cl131_root']);from cl131 import scoring
    scoring.H5Truth=deny
    from p14_roles import make_roles
    from p14_writer import wrapped
    run=T.run_truth_stage;writer=T.persist_raw_gains;detached=T.detached_argv;exchange=T.FileJournal.exchange
    def synthetic(*a,**k):
        k['create_roles']=make_roles;return run(*a,**k)
    def raw(*a,**k):return wrapped(writer,*a,**k)
    def argv(*a,**k):
        result=detached(*a,**k)
        if Path(result[2])!=ROOT/'amendment04/cl286_truth.py':raise ValueError('detached entry differs')
        result[2]=str(ROOT/'p14_entry.py');return result
    def deadline(self,payload,role):
        old=self.session.transport['ack_wait_hours'];inject=cfg['p14']['case']=='N' and role=='C1' and self.session.generation==1
        if inject:self.session.transport['ack_wait_hours']=2/3600
        try:return exchange(self,payload,role)
        finally:
            if inject:self.session.transport['ack_wait_hours']=old
    T.run_truth_stage=synthetic;T.persist_raw_gains=raw;T.detached_argv=argv;T.FileJournal.exchange=deadline
    from multiprocessing.process import BaseProcess
    original=BaseProcess.start
    def start(self,*a,**k):
        if getattr(self._target,'__name__','')=='run_role':
            with (ROOT/'ROLE_SPAWNS.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps(dict(role=self._args[3],at=time.time(),pid=os.getpid(),path_sha256=hashlib.sha256(json.dumps(sys.path).encode()).hexdigest()))+'\n')
        return original(self,*a,**k)
    BaseProcess.start=start
    return T
