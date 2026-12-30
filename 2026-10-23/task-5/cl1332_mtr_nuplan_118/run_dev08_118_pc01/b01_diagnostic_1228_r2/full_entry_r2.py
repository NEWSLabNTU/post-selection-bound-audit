"""Full Python payload, one common module dictionary per execution, PC memory doubles only.
No shell, system filesystem behind Path, child, GPU, model, package import or SSH.
Only the four local candidates, pinned originals and this handoff are real files.
"""
from pathlib import Path, PurePosixPath
import ast,builtins,contextlib,hashlib,io,json,sys,traceback
from types import SimpleNamespace as Obj
W=Path(__file__).resolve().parent
OLD=W.parent/'b01_diagnostic_1228'
ORIGINAL={
    "REQ_D01.sh": "7682ac18b161099c4db37c0db6b0f192f57d3559031219b80efc1aec183bbb6c",
    "REQ_G01.sh": "2f9894d1bcea52bf00ca82c18e79f435fa1300f4fb37a31b1ee3a7f6ca5affa7",
    "REQ_F01.sh.in": "6db747990aaa625a2d14feedf1523a4a71139a96b4aa9e062b736d6abdc430de",
    "REQ_J01.sh.in": "7fd6b72dd35d2d8ea31c4c9c1ad80967d9fe2979bfad03f8e508f10e0d3b9663"
}
E=PurePosixPath('/home/thsxw/mtr_eval_118_20261212')
P=E/'prod_r1'
N=PurePosixPath('/home/thsxw/labdrive_home/mtr_formal/nuplan')
PY='/home/thsxw/cl820/cl823/venv/bin/python'
GPU='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
CASE='DEV08_CAUSE28_R2'
PARAMETERS={'D01':('run','precision28.py',3,10752,48),'G01':('geometry','neighbours28.py',4,4608,12)}
SAMPLE=[22000,100*2**30,110000000000,900000000000]
VERSIONS={'torch':'fixture-t','numpy':'fixture-n'}
def sha(b):return hashlib.sha256(b).hexdigest()
def data(obj):return (json.dumps(obj,sort_keys=True)+'\n').encode()
def check(k,got,want):
    print(k,'observed',got,'expected',want,flush=True)
    if got!=want:raise ValueError(k)
def source(name,expect):
    old=(OLD/name).read_bytes()
    raw=(W/name).read_bytes()
    check('original '+name,sha(old),expect)
    check('only r2 delta '+name,sha(raw.replace(b'from importlib import metadata as package_metadata\n',b'from importlib import metadata\n')
          .replace(b'package_metadata.version(k)',b'metadata.version(k)').replace(b"CASE='DEV08_CAUSE28_R2'",b"CASE='DEV08_CAUSE28'")),expect)
    lines=raw.decode().splitlines(keepends=True)
    check('diff positions',[i for i,(a,b) in enumerate(zip(lines,old.decode().splitlines(keepends=True)),1) if a!=b],[8,24,141])
    check('first + shell',lines[:4],['nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?\n',
        'set -eu\n','umask 077\n',"exec "+PY+" -IB -X utf8 - <<'END_ACTION_08'\n"])
    check('end',lines[-1],'END_ACTION_08\n')
    check('original bundle unchanged',sha(lines[-3].encode()),sha(old.splitlines(keepends=True)[-3]))
    check('entry unchanged',lines[-2].encode(),old.splitlines(keepends=True)[-2])
    bundle=ast.literal_eval(lines[-3].split('=',1)[1])
    for k,(s,d) in bundle.items():check(name+' '+k,sha(s.encode()),d)
    print('PC candidate',name,sha(raw),len(raw),'bytes')
    return ''.join(lines[4:-1]),bundle,sha(raw)

class VersionUnavailable(Exception):pass

def scenario(stage,payload,original_bundle,fail,store,roots):
    mode,program,n,mem,host=PARAMETERS[stage]
    root=P/(CASE+'_'+stage)
    job=P/'jobs/checks_gpu1_s08_w2/gpu1_cert_off_s08.json'
    ledger=P/'tools/ledger_4090_s08_pc.py'
    gate=P/'score_gates_r2'
    b10=P/'DEV08_CHECK27_A01/B01/b10_s08'
    inputs={}
    events=[]
    writes=[]
    runs=[]
    queried=[]
    created=[]
    accessed=[]
    cards=[]
    failures=[]
    print('SCENARIO',stage,'version fault' if fail else 'normal',flush=True)
    class Virtual(PurePosixPath):
        def resolve(self,strict=False):return self
        def is_symlink(self):return False
        def is_file(self):return self in inputs or self in store
        def is_dir(self):return self in roots
        def mkdir(self,mode):
            check('exclusive virtual directory',(str(self),mode,self in roots),(str(root),0o700,False))
            roots.add(self)
            created.append(self)
        def read_text(self):
            if str(self)!='/proc/meminfo':raise ValueError('unexpected text input')
            return 'MemAvailable: %d kB\n'%(SAMPLE[1]//1024)
        def read_bytes(self):
            accessed.append(self)
            return store[self] if self in store else inputs[self]
        def open(self,how):
            if how=='rb':return io.BytesIO(self.read_bytes())
            if how!='xb' or self.parent not in roots or self in store or self.parent!=root:raise ValueError('virtual write')
            writes.append(self)
            return Sink(self)
    class Sink(io.BytesIO):
        def __init__(self,p):super().__init__();self.path=p
        def fileno(self):return 99
        def close(self):
            if not self.closed:store[self.path]=self.getvalue()
            super().close()
    def version(k):
        queried.append(k)
        if fail and k=='numpy':raise VersionUnavailable(k)
        return VERSIONS[k]
    def card(cmd,text,timeout):
        cards.append((cmd,text,timeout))
        return '1, '+GPU+', NVIDIA GeForce RTX 4090, '+str(SAMPLE[0])+'\n'
    def exit_mock(code):raise SystemExit(code)
    def meta(p):return {P:(201,2),N:(202,3)}[p]
    def seed():
        # After the first survey only. Rebind ONLY the external-file pins in this private
        # fixture namespace to actual digests of generated stand-ins. No function replaced.
        def add(p,x,k=None):
            buf=data(x)
            inputs[p]=buf
            if k is not None:ns[k]=sha(buf)
            return sha(buf)
        actions={'mock%03d'%i:list(range(32)) for i in range(100)}
        orders={w+':'+str(q):[[2,1,3,4],[1,3,2,4],[1,2,4,3],[4,3,2,1]] for w in actions for q in actions[w]}
        markers=[dict(window=w,q=q,order=i,informative=True) for w in actions for q in actions[w] for i in range(4)]
        add(gate/'B10_ORDERS.json',dict(production=dict(actions=actions,orders=orders)),'ORDERS')
        add(gate/'gate_evidence_mtr.py','synthetic gate bytes','GATE')
        add(ledger,'synthetic program bytes','CODE')
        add(job,dict(seed=20261008,checkpoint_sha256=ns['CK'],kind='ledger',purpose='check',
            packing='certificate',batch=1,mode='real',order='natural',name='gpu1_cert_off_s08',
            gpu_uuid=GPU,gpu_name='NVIDIA GeForce RTX 4090',windows_total=2915,strict=False,
            formal_config_sha256=ns['EVAL'],windows_jsonl_sha256=ns['WL'],windows_jsonl=str(N/'dev_input_20261212/WINDOWS.jsonl'),
            inputs_root=str(N/'dev_input_20261212/windows'),lineage=str(E/'payload/WEIGHTS_08_E40.json')),'JOB_SHA')
        add(P/'payload/EVAL_08_118_GPU1.json','synthetic config bytes','EVAL')
        add(E/'payload/WEIGHTS_08_E40.json',dict(epoch=40,weights_sha256=ns['CK'],run_id=ns['RUN']),'WEIGHTS')
        add(E/'payload/A1_DERIVED_FROM_06_SEED08.json','synthetic A1 bytes','A1')
        add(E/'tools/formal_model_118.py','synthetic builder bytes','BUILDER')
        code={PurePosixPath(rel).name:add(E/'tree/label_free_entry'/rel,'mock '+rel)
              for rel in ['throughput/entry_tp.py','work/editor.py']}
        add(N/'ledgers_4090_20261212/prod_formal_s08/HEADER.json',dict(code=code),'HEADER')
        if stage=='D01':
            add(b10/'DETAIL.json',dict(rows=markers),'DETAIL')
            add(b10/'SUMMARY.json',dict(seed=20261008,status='over_line',job_sha256=ns['JOB_SHA'],
                orders_sha256=ns['ORDERS'],checkpoint_sha256=ns['CK'],detail_sha256=ns['DETAIL'],
                program_sha256=ns['GATE'],labels_read=False),'SUMMARY')
        return markers
    def capture(tag,line,flush):
        e=json.loads(line)
        events.append((tag,e))
        if tag=='PLAN':markers.extend(seed())
    def run(cmd,*,env,cwd,stdin,stdout,stderr):
        runs.append(str(cwd))
        expected=[PY,'-B','-u',str(root/program),mode,'--program',str(ledger),'--job',str(job),
                  '--job-sha',ns['JOB_SHA'],'--orders',str(gate/'B10_ORDERS.json'),'--orders-sha',ns['ORDERS'],
                  '--helpers',str(root),'--out',str(root/'result'),'--workers',str(n),'--limit','0']
        if stage=='D01':expected+=['--b10',str(b10)]
        check('command and parameters',cmd==expected,True)
        check('working and outputs',(cwd,stdin,stdout.path,stderr.path),(root,-3,root/'stdout.local',root/'stderr.local'))
        check('before launch',[k for k,r in events],['RESOURCES','PLAN','RESOURCES','BEGIN'])
        check('source command',json.loads(store[root/'source.json'])['cmd']==cmd,True)
        check('job binding',(env['CUDA_VISIBLE_DEVICES'],env['PYTHONHASHSEED'],env['PYTHONPATH'],
            env['CUBLAS_WORKSPACE_CONFIG'],env['OMP_NUM_THREADS']),(GPU,'20261008',str(P/'tools'),':4096:8','1'))
        for name,(code,d) in original_bundle.items():check('staged '+name,sha(store[root/name]),d)
        out=root/'result'
        workers=[0]*n
        for i in range(n):
            rows=[r for r in markers if int(r['window'][4:])%n==i]
            controls=[1 for r in rows if r['q']==0 and r['order']==0] if stage=='D01' else []
            flags=dict(matmul_precision='highest',device_name='NVIDIA GeForce RTX 4090',
                       deterministic_algorithms=False,cudnn_benchmark=False,mode='real')
            store[out/('part_%02d.json'%i)]=data(dict(rows=rows,controls=controls,flags=flags))
            if stage=='D01':
                store[out/('axis_%02d.json'%i)]=data(dict(layers=2,dimensions=[[1,64,7],[1,64,7]],
                    observations=2*(len(rows)+len(controls)+len(rows)//4)))
        store[out/'ROWS.json']=data(markers)
        summary=dict(worker_rc=workers,parts=n,job_sha256=ns['JOB_SHA'],orders_sha256=ns['ORDERS'],
                     program_sha256=sha(store[root/program]),labels_read=False)
        if stage=='D01':
            summary.update(rules={k:True for k in ('D1','D2','D3','D4')},status='pass',
                           b10_detail_sha256=ns['DETAIL'],facts=dict(controls=100,orders=12800))
        else:summary.update(rows=12800,rows_sha256=sha(store[out/'ROWS.json']),what='geometry')
        store[out/'SUMMARY.json']=data(summary)
        return Obj(returncode=0)
    def trace(tb):
        failures.append([(x.name,x.lineno) for x in traceback.extract_tb(tb)])
        return traceback.extract_tb(tb)
    markers=[]
    modules={
        'sys':Obj(executable=PY,version='mock-python 0',exit=exit_mock),
        'os':Obj(stat=lambda p:Obj(st_dev=meta(p)[0]),path=Obj(lexists=lambda p:p in roots or p in store),
                 environ={},fsync=lambda fd:None),
        'subprocess':Obj(check_output=card,run=run,DEVNULL=-3),
        'shutil':Obj(disk_usage=lambda p:Obj(free=SAMPLE[meta(p)[1]])),
        'time':Obj(time=lambda:1000+len(events)),
        'socket':Obj(gethostname=lambda:'newslab-118-server'),
        'json':json,'pathlib':Obj(Path=Virtual),'importlib':Obj(metadata=Obj(version=version)),
        'hashlib':hashlib,'traceback':Obj(extract_tb=trace)}
    def importer(name,*args):return modules[name]
    permitted='int str range bool iter tuple type len all next bytes set zip frozenset sorted sum list dict enumerate ValueError Exception RuntimeError min max abs any float'.split()
    safe={k:getattr(builtins,k) for k in permitted}
    safe.update(__import__=importer,print=capture)
    ns={'__builtins__':safe,'__name__':'__main__'}
    rc=None
    try:exec(compile(payload,'<memory-entry-'+stage+'>','exec'),ns,ns)
    except SystemExit as e:rc=e.code
    print('mock events',[(k,r.get('kind'),r.get('at')) for k,r in events],'mock stack',failures)
    check('single unmodified Python namespace',ns['metadata'].__globals__ is ns and
          ns['survey'].__globals__ is ns and ns['package_metadata'] is modules['importlib'].metadata,True)
    check('test exit',rc,1 if fail else 0)
    check('query sequence',queried,['torch','numpy']*(1 if fail else 2))
    if fail:
        check('early stop',[k for k,_ in events],['ENGINEERING_STOP','END_08_DIAG'])
        first,last=[r for k,r in events]
        check('cause',(first['kind'],first['stage'],last['stage'],last['rc']),('VersionUnavailable',stage,stage,1))
        check('before root, generated files, source, process',[created,writes,accessed,inputs,runs,cards],[[],[],[],{},[],[]])
        return
    check('distinct root',created,[root])
    check('one mock invocation',runs,[str(root)])
    check('events',[k for k,_ in events],['RESOURCES','PLAN','RESOURCES','BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
    check('card rounds',cards,[(['nvidia-smi','-i',GPU,'--query-gpu=index,uuid,name,memory.free','--format=csv,noheader,nounits'],True,30)]*2)
    for idx in (0,2):
        sample=events[idx][1]
        check('resources',sample,dict(host='newslab-118-server',python='mock-python',packages=VERSIONS,
            devices=[201,202],free_B=SAMPLE[2:],host_B=SAMPLE[1],gpu1_mib=SAMPLE[0],when=1000+idx))
    check('plan',events[1][1],dict(stage=stage,workers=n,required=[mem,host*2**30,40000000000,500000000000],owed=[0]*4,when=1001))
    check('before source metadata',set(inputs)<=set(accessed),True)
    check('D-only files touched',b10/'DETAIL.json' in accessed and b10/'SUMMARY.json' in accessed,stage=='D01')
    check('only own writes',all(p.parent==root for p in writes),True)
    check('child exit',json.loads(store[root/'process.exit.json']),dict(stage=stage,rc=0,when=1004))
    check('reported exit',events[4][1],dict(stage=stage,rc=0,when=1004))
    proof=store[root/'review.json']
    review=json.loads(proof)
    check('result identity',(review['stage'],review['case']['group'],review['case']['seed'],review['case']['stamped_by'],
          review['state'],review['rc'],review['parents'],review['worker_rc'],review['workers']),
          (stage,CASE,20261008,stage,'checked',0,{},[0]*n,n))
    check('result pins',all(review[key]==sha(store[root/'result'/file]) for key,file in
         [('rows','ROWS.json'),('summary','SUMMARY.json')]),True)
    check('receipt',events[5][1]==dict(stage=stage,state='checked',proof=sha(proof),rc=0,workers=n,when=1005),True)
    check('end',events[6][1],dict(stage=stage,rc=0,when=1006))
def main():
    check('builder',sha((W/'make_r2.py').read_bytes()),'d6144e265694f152f4d90c1dec907d359986ec2dec6abf71aeaf10ca7932edb4')
    prepared={name:source(name,d) for name,d in ORIGINAL.items()}
    roots=set()
    store={}
    for stage in PARAMETERS:
        name='REQ_'+stage+'.sh'
        payload,bundle,pin=prepared[name]
        scenario(stage,payload,bundle,False,store,roots)
        scenario(stage,payload,bundle,True,{},set())
        check('unchanged '+name,sha((W/name).read_bytes()),pin)
    check('two isolated virtual roots',sorted(map(str,roots)),sorted(str(P/(CASE+'_'+tag)) for tag in PARAMETERS))
    print('PC_ONLY, two full outer simulations and two version faults. No original science, real station operation or authority.')
if __name__=='__main__':
    with (W/'records/full_entry_r2.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
