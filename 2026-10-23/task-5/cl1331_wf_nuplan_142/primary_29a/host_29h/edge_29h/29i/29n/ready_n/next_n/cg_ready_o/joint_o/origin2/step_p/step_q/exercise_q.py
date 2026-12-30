"""29Q: CL812 pure mapping -> one verified JSON buffer -> same-stream native reader.
All keys, groups, arrays, bindings and witnesses are fictitious. No operational entry.
"""
import ast
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import traceback
import types
os.environ['OPENBLAS_NUM_THREADS'] = os.environ['OMP_NUM_THREADS'] = '1'

HERE = Path(__file__).resolve().parent
STORE = HERE/'records'/'fiction_q.h5'
PRODUCER = [2409,"cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_prepare_241.py","f2c12a84940a23ac7b972d4155e5f9f399948c2a120ac1341fab10b1fa1b9983"]
SOFTWARE = [[6444,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py","a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"],
            [6425,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py","fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"],
            [6426,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py","504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"],
            [6644,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py","a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094"],
            [6654,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py","a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"],
            [7111,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/native_dev_p.py","04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45"],
            [7220,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/native_dev_q.py","98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1"]]
BASIS = [[7210,"cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md","7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"],
         [7211,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt","96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"],
         [7012,"cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
         [7013,"cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
         [7014,"cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
         [7177,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/HANDOFF_GROUP_SOURCE_29P.md","dfd7aae8cea3ff12f16c590ebecde48e66a84ffe7ca5fe50d861fa492004a001"],
         [7178,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/CLAIMS_HANDOFF_GROUP_SOURCE_29P.txt","18fe390ab8f2131551dbc35626fd68b4ea2c951ee0a1ded9cbb70af9defdab31"],
         [7156,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/HANDOFF_HOLDER_29P.md","614a24afbd8a5d1f8bd57045df17dbc594dec295870cd8f4bb6ffb7753edcbd6"],
         [7157,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/CLAIMS_HANDOFF_HOLDER_29P.txt","725affd17e242a1eaaf95d947bf423efebd3ab02c40c0c4dcc87f35d8ba3684e"],
         [7141,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/STOP_CL812_DIAG_29P.md","4bd65dca1e0716ebf5cb37ef9610cbf3b02f531724540ad380bb379d139f37fc"],
         [7142,"cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/diag_p1/CLAIMS_STOP_CL812_DIAG_29P.txt","a76605d3bc176cc61ac8383dae24091804fd8e1bf280c662e7de49af134393a2"],
         [7022,"cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md","b6b497b739a36c5590b3367bf5b02e11d7f61c362e175054b46e03121ef3d370"],
         [7040,"cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt","ba334d55518e17a73c747e7acfc270852c80a5f33fb8d5ba9688a1f71af96d92"],
         [2409,"cl812_wayformer_s06_dev_scoring_prelaunch/exec/s08_prepare_241.py","f2c12a84940a23ac7b972d4155e5f9f399948c2a120ac1341fab10b1fa1b9983"],
         [6654,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/access2/holder_o.py","a1a9b22ed961b8f53a3f356f794eff4b97eacd50ed66381e6283bb07aee56f6a"],
         [6405,"cl958_reviewer_tools_v6/r3/gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
         [6425,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/projection_ready.py","fee051490c9ec2d2f5fd190b4f039e9a72f46f77deca170643e7a1b9a4248e49"],
         [6426,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/reader_ready.py","504e2e98fbfd74314ac8bdc21422c184a58857ff966c95b240da140c9abf8571"],
         [6444,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/origin_ready.py","a5dc293c802ae266552aa62bbf9c5bdc384b84c07b833b522a3b98091a73717c"],
         [6644,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/native_s0.py","a4e321441d83eb3bdaa1ad45d05885dd3095f6d8f005fe43a6b32df86e2b0094"],
         [6824,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/transfer_o.py","af1443ea3491bf287e35083db63f5e587ead0abea3b7b667eeff080347ac8019"],
         [7111,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/native_dev_p.py","04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45"],
         [7117,"cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/PORT_P.md","38c960c6216ae7f173a154d8c939a2c3acd2ba624296082e55fcefa52228f013"]]
CASES = [["container","group object"],
         ["duplicate","ambiguous group JSON"],
         ["missing","group membership"],
         ["extra","group membership"],
         ["different","group membership"],
         ["empty","invalid group"],
         ["number","invalid group"],
         ["dot","invalid group"],
         ["slash","invalid group"],
         ["alias","repeated group"],
         ["nul","group name"],
         ["order","ordered group source"],
         ["pin","ordered group source"],
         ["witness","group proof"]]
N = 2915
SEED = 20261006
KEYS = tuple('%064x'%i for i in range(1,N+1))
NAMES = tuple('格 %04d '%((i*997)%N) for i in range(N))
EXPECTED = tuple(zip(KEYS,NAMES))


def check(label, observed, expected, report=True):
    if report or observed!=expected:
        print(label, 'observed', observed, 'expected', expected, flush=True)
    if observed!=expected:
        raise AssertionError(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def verified(item, verbose=False):
    ref,path,pin = item
    data=Path(path).read_bytes()
    check('C%d'%ref,sha(data),pin,verbose)
    return data


def imports():
    for item in SOFTWARE:
        src=verified(item)
        target=Path(item[1])
        check('no shadow',target.stem in sys.modules,False,False)
        module=types.ModuleType(target.stem)
        module.__file__=str(target.absolute())
        sys.modules[target.stem]=module
        exec(compile(src,module.__file__,'exec'),module.__dict__)


def premise_check():
    refs={item[0]:verified(item,True) for item in BASIS}
    for a,b in [(7210,7211),(7177,7178),(7156,7157),(7141,7142),(7022,7040)]:
        raw=refs[b].decode('utf-8-sig').splitlines()
        check('C%d receipt'%a,raw[1],'draft sha256 after fill: '+sha(refs[a]))
        check('C%d end'%b,raw[-1],'RESULT: PASS')


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def producer():
    # Extract only the already published, pure dictionary function. No imports,
    # module body, registered input, manifest, sidecar, file access or groups().
    tree=ast.parse(verified(PRODUCER))
    found=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='mapping']
    check('pure CL812 function',[(n.lineno,n.end_lineno) for n in found],[(73,84)])
    scope={'require':require}
    exec(compile(ast.Module(body=found,type_ignores=[]),'CL812:73-84','exec'),scope)
    wanted={(str(i+10000),str(i+1)):key for i,key in enumerate(KEYS)}
    rows=[dict(scenario_id=i+10000,center_objects_id=i+1,group_name=NAMES[i])
          for i in reversed(range(N))]
    result=scope['mapping'](wanted,rows)
    check('generated window pairs',(len(result),result==dict(EXPECTED)),(N,True))
    check('JSON insertion order inverse to signed order',tuple(result)==KEYS[::-1],True)
    return result


def encode(obj):
    return (json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n').encode()


def verify_map(table):
    import origin_ready as o
    import native_dev_q as q
    blob=encode(table)
    pin=sha(o.canon(KEYS))
    real=q._ordered(q._decode(blob),KEYS,pin)
    check('exact key/name sequence', (len(real), real==EXPECTED), (N,True))
    for label,expected in CASES[:-1]:
        changed=table.copy()
        keys=KEYS
        commitment=pin
        if label=='container': changed=list(table.items())
        if label=='missing': changed.pop(KEYS[0])
        if label=='extra': changed['e'*64]='not-a-member'
        if label=='different': changed['e'*64]=changed.pop(KEYS[0])
        wrong={'empty':'','number':100,'dot':'.prefix','slash':'a/b','nul':'a\x00b'}
        if label in wrong: changed[KEYS[0]]=wrong[label]
        if label=='alias': changed[KEYS[1]]=NAMES[0]
        if label=='order': keys=(KEYS[1],KEYS[0])+KEYS[2:]
        if label=='pin': commitment=sha(b'unrelated')
        raw=encode(changed)
        if label=='duplicate':
            extra=encode({KEYS[0]:NAMES[0]})
            raw=raw[:-2]+b','+extra[1:]
        reason='accepted'
        try:
            q._ordered(q._decode(raw),keys,commitment)
        except o.Stop as exc:
            reason=str(exc)
        check('mutation '+label,reason,expected)
    return blob


def fixture():
    f=io.BytesIO()
    with h5py.File(f,'w') as out:
        for n,name in enumerate(NAMES):
            g=out.create_group(name)
            a=np.zeros((30,2),dtype='<f4')
            a[:,0]=n
            a[:,1]=np.arange(30)
            g.create_dataset('center_gt_trajs',data=a)
            g.create_dataset('center_gt_trajs_mask',data=np.ones(30,dtype='u1'))
    body=f.getvalue()
    with STORE.open('xb') as target:
        check('synthetic file bytes',target.write(body),len(body))
    return sha(body)


def connect(blob,pin,veto):
    import holder_o as h
    import native_dev_q as q
    import origin_ready as o
    import reader_ready as r
    from native_s0 import Snapshot

    def d(label):
        return sha(('q-only:'+label).encode())
    common=dict(dev_store=pin,group_map=sha(blob))
    src={'shared':{'common':common}}
    sysrow=dict(projection=d('projection'),authorization=d('approval'),reservation=d('reserve'))
    hdr=dict(common,scope=o.ORDER,registration=o.PLAN,program=o.ENGINE,runtime=d('environment'),
             columns=d('columns'),roster=d('roster'))
    body=o.canon(dict(seed=SEED,arm=o.ARM,profile='BOUND_DEV',windows=N,days=40,
                      common=hdr,system=sysrow))
    snap=Snapshot(SEED,o.basis(SEED,src),d('generation'),{},KEYS,{},
                  dict(columns=hdr['columns'],roster=hdr['roster'],projection=sysrow['projection']))
    proof=dict(generation=snap.generation,keys=sha(o.canon(KEYS)))
    scope=dict(seed=SEED,binding_sha256=sha(body),generation=proof['generation'])
    reference=dict(EXPECTED)
    if veto:
        # Only the independent expectation for one key is altered.
        reference[KEYS[-1]]='veto'
    events=[]
    streams=[]
    read=[]
    opened=[]

    class Holder:
        # No resolve_groups, path, auxiliary lookup or fallback.
        def admit(self,identity,reg,fields):
            check('admission',identity==scope and reg==o.PLAN and fields==h.FIELDS,True)
            return dict(split='dev',purpose='scoring',unlocked=True,registration_sha256=o.PLAN)
        def acquire(self):
            events.append('stream')
            streams.append(STORE.open('rb',buffering=0))
            return streams[-1]
        def groups(self):
            events.append('groups')
            return blob

    class Trace:
        def confirm(self,phase,envelope,generation):
            if phase!='FETCH':
                events.append(phase)
            return envelope==port.envelope and generation==snap.generation
        def admission(self,s,g,f):
            return s==scope and f is h.FIELDS
        def same_store(self,f,ident):
            return (len(streams)==1 and f is port.stream.raw and
                    f.fileno()==streams[0].fileno() and r.identity(streams[0])==ident)
        def whole_file(self,f,ident,n,expected):
            events.append('whole')
            return self.same_store(f,ident) and n==ident[2] and f.tell()==0 and expected==pin
        def mapping(self,raw,pairs,keys):
            events.append('mapping')
            check('buffer and keys', (raw is blob,keys==KEYS,len(pairs)),(True,True,N))
            check('all mappings before open',pairs==EXPECTED and not opened,True)
            return pairs==tuple((key,reference[key]) for key in keys)
        def same_reader(self,session,f,gen,fields):
            opened.append(session)
            return session.stream is f and self.same_store(f,gen) and fields is h.FIELDS
        def begin(self,n,k,fields):
            return n==len(read)+1 and k==KEYS[n-1] and fields is h.FIELDS
        def same_pair(self,session,ref,key,a,m,fields):
            name=reference[key]
            return (session is opened[0] and ref==name and a.file.id==m.file.id==session._file.id and
                    a.name=='/'+name+'/center_gt_trajs' and m.name=='/'+name+'/center_gt_trajs_mask')
        def complete(self,n,key,fields):
            return n==len(read)+1 and key==KEYS[n-1] and fields is h.FIELDS
        def key(self,n,k):
            read.append(k)
            return n==len(read)
        def closed(self,session,n,full):
            return session.closed and not session._file.id.valid and n==N and full
        def end(self,scope_arg):
            events.append('end')
            return scope_arg==scope and streams[0].closed

    dev=q.Development(Holder(),seed=SEED,expected_sha256=sha(body),binding_bytes=body,proof=proof)
    port=h.Port(snapshot=snap,src=src,expected_sha256=sha(body),binding_bytes=body,
                authority=Trace(),dev=dev,proof=Trace())
    port.phase='START'  # pre-projection handoff is outside this test
    cursor=r.DevelopmentCursor(SEED,sha(body),KEYS,common,port,
                               lambda phase:port.confirm(phase,port.envelope))
    result='accepted'
    try:
        for i,k in enumerate(KEYS):
            key,xy,valid=cursor.fetch(k)
            check('ordinal '+str(i),key==k and (xy[:,0]==i).all() and
                  (xy[:,1]==np.arange(30)).all() and valid.all(),True,False)
        cursor.finish(len(KEYS))
    except o.Stop as exc:
        result=str(exc)
        if not cursor.closed:
            cursor.abort()
    check('mapping receipt',result,CASES[-1][1] if veto else 'accepted')
    sequence=['RESERVED_BEFORE_DEV','stream','whole','groups','mapping']
    check('source order',events,sequence+([] if veto else ['OPEN_ONCE','CLOSED','end']))
    check('stream, hashes, closed',(len(streams),cursor.hashes,streams[0].closed),(1,1,True))
    check('open, reads, exact order, end',(len(opened),len(read),tuple(read)==KEYS,port.proved),
          (0,0,False,False) if veto else (1,N,True,True))


def main():
    me=Path(__file__).resolve()
    plan=HERE/'PLAN_Q.tsv'
    check('script',sha(me.read_bytes()),sys.argv[1])
    check('plan',sha(plan.read_bytes()),sys.argv[2])
    imports()
    if len(sys.argv)==4:
        connect(encode(dict(reversed(EXPECTED))),sys.argv[3],True)
        return
    premise_check()
    print('local only',sys.version,h5py.__version__,h5py.version.hdf5_version,np.__version__)
    encoded=verify_map(producer())
    check('witness test uses same fixture bytes',encoded==encode(dict(reversed(EXPECTED))),True)
    pin=fixture()
    print('fiction only',pin)
    sub=subprocess.run([sys.executable,'-IB','-X','utf8',str(me),sys.argv[1],sys.argv[2],pin],
                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    print(sub.stdout.decode('utf-8',errors='replace'))
    check('veto child exit',sub.returncode,0)
    connect(encoded,pin,False)
    check('synthetic unchanged',sha(STORE.read_bytes()),pin)
    for item in SOFTWARE+[PRODUCER]:
        verified(item,True)
    check('script retained',sha(me.read_bytes()),sys.argv[1])
    check('plan retained',sha(plan.read_bytes()),sys.argv[2])
    print('PASS',N,'synthetic pairs in signed order, one integrated member,',len(CASES),'planned negatives')


if __name__=='__main__':
    try:
        import numpy as np
        import h5py
        main()
    except BaseException:
        traceback.print_exc(file=sys.stdout)
        sys.exit(1)
