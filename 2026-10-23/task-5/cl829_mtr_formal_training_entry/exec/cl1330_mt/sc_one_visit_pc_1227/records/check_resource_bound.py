from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
import traceback,subprocess,types,ast,csv
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
refs={**{"1682": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource.py", "c519f0fffc2253749d0ea96f113d2db98386730352e847bc276f9593214fb2cb"], "1683": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\PLAN_RESOURCE_27.md", "f9afe3ccb9eecb81dbbf2ecdfc10201f9d6957f3fc1119ec1bb43b46c3561cb2"], "1684": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_PLAN_RESOURCE_27.txt", "c8267d3db57ca03bbdf6653665f5ca25060d2d3cef12ead7b61c2fd0abb7acee"], "1686": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_resource.txt", "68a5df36ecbdaad50f855dd62f1b01d8ef0a7c67cb45b3389c8aaa9ab993fd0f"], "1688": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_raw.txt", "5033d5b6b32f51e4ad6fc5c5b86e60590fa72f96338ca58f9d494e818aae2298"], "1694": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_cause.txt", "9f38cdbc212bc15c9d99323e7b3c0344019e0b8cdc094afad03e7c3049a59f02"], "1706": ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_resource_bound.py", "eb14d3181ff93dd0e62fc763069a6026f0b5ff599933c3e2d4dda9485303cae7"]},"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1638":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"],"1641":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1642":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1643":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],"1644":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"],"1649":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\check_visit.txt","5c37cab3b90da04836f3fc3edf761d8db213d2508314e1117c8046c1fb361a17"],"1652":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\standin_files.tsv","8a8a1f2d879983941152a8c05b27c8743e43100637b6a6c90e1e4d3a95177ad9"],"1674":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\resource27.py","a7c122b5ea46ef9d3c60cadb0d36d33d08bfb18fa3e86c1386ec49f9e978f9ea"],"1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1677":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1678":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_delta.diff","e575fac37e5a40fabb2dc68e193fe89c647530b637b42c88b1cfde26add4f4a1"],"1680":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resource_order.txt","b5b2a05423a4b848439aad759ddb6e3df54ed77b0302f0b2410699f07a79ae15"],"1681":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_resource.py","bf4c0f97d4751207f295d17aea64e87a418fab0a463b44eb1362e6c27a2a5ac6"]}
ck('args',len(sys.argv),4)
def pins(phase):
    for k,(p,h) in refs.items():ck(phase+' '+k,sha((root/p).read_bytes()),h)
    for k,h in zip(('PLAN_BOUND_RESOURCE_27.md','CLAIMS_PLAN_BOUND_RESOURCE_27.txt'),sys.argv[2:]):
        ck(phase+' '+k,sha((home/k).read_bytes()),h)
pins('before')
receipt=(home/'CLAIMS_PLAN_BOUND_RESOURCE_27.txt').read_text(encoding='utf-8-sig').splitlines()
ck('signed',(receipt[-1],any(sys.argv[2] in s.lower() for s in receipt)),('RESULT: PASS',True))
for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[k]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
sys.path[:0]=[str(home),str(rec)]
import visit_receive_resource as R
import mock_resource_bound as M
def js(path):return json.loads(path.read_bytes())
req=R.REQUEST.read_bytes()
g=M.load(req)
cfg=js(R.CONFIG)
old=js(home/'contract.json')
ck('reference from approved release',g['EXPECTED_EXECUTABLE'],js(root/refs['1513'][0])['interpreter']['sha256'])
ck('contract follows shell',g['CONTRACT'],cfg['contract'])
ck('actual algorithms',{k:sha(v.encode()) for k,v in g['PROGRAMS'].items()},old['programs'])
ck('new request hash',sha(req),cfg['request'])
guard=(home/'resource27.py').read_bytes()
marker=b"if __name__=='__main__':\n    try:status=resource_entry()\n"
ck('entry count',req.count(guard+marker),1)
ck('reverse delta',sha(req.replace(guard+marker,marker.replace(b'resource_entry()',b'station()')).replace(cfg['contract'].encode(),old['contract'].encode())),old['request'])
pc_orig=(home/'visit_receive.py').read_bytes()
pc_new=(home/'visit_receive_resource.py').read_bytes()
ck('only three receiver bindings',sha(pc_new.replace(sha(R.CONFIG.read_bytes()).encode(),sha((home/'contract.json').read_bytes()).encode()).replace(b'one_visit_resource.sh',b'one_visit.sh').replace(b'contract_resource.json',b'contract.json')),sha(pc_orig))
_,policy=M.F.sample(g,'positive')
base=rec/'resource_standins_bound'
base.mkdir()
def record(p):return sha(p.read_bytes())
with (rec/'standin_files.tsv').open(encoding='utf8') as f:
    archive={home/row[2]:row[4] for row in list(csv.reader(f,delimiter='\t'))[1:]}
frozen={}
for k in ('first.json','tail.json'):
    p=rec/'standins'/'positive'/'custody'/'packet'/k
    ck('original synthetic '+k,record(p),archive[p])
    frozen[k]=archive[p]
def one(case,expected):
    say('BEGIN',case)
    folder=base/case
    folder.mkdir()
    pc,w,c=R.components()
    pc.PUBLIC=folder/'public'
    pc.PUBLIC.mkdir()
    pc.PRIVATE=folder/'custody'
    pc.PRIVATE.mkdir()
    pc.TARGET=pc.PRIVATE/'packet'
    def inspect(*paths):
        for p in paths:
            if p.resolve()!=p or not p.exists() or p!=pc.PRIVATE and pc.PRIVATE not in p.parents:raise RuntimeError('test root')
            pc.verify_acl(dict(owner=pc.SID,me=pc.SID,aces=[dict(who=pc.SID,type=0,right=2032127,prop=0,
                          inherit=3 if p.is_dir() else 0)]),p.is_dir())
        return len(paths)
    pc.inspect=inspect
    proc=[]
    events=[]
    def spawn(unused,**kwargs):
        if proc or kwargs['shell'] is not False:raise RuntimeError('second call')
        p=subprocess.Popen([sys.executable,'-IB','-X','utf8',str(rec/'mock_resource_bound.py'),str(folder),case],**kwargs)
        proc.append(p)
        return p
    def emit(*args):
        events.append(args[0])
        if args[0]=='first' and case=='positive' and proc[0].poll() is None:
            with (folder/'ack').open('xb') as f:f.write(b'first received')
    recv=R.Receiver(pc,c,policy,emit)
    result=recv.execute(w,spawn)
    data=pc.TARGET
    ticket=pc.PUBLIC/('0001_'+pc.HOST)
    meta=js(ticket/'meta.json')
    h=record(data/'stdout.txt')
    e=record(data/'stderr.txt')
    ck('single port exit',(len(proc),proc[0].poll(),meta['rc'],recv.rc,result),(1,expected,expected,expected,int(expected!=0)))
    ck('registrar and raw',(meta['request_sha256'],meta['stdout_sha256'],meta['stderr_sha256'],e),
                           (cfg['request'],h,e,sha(b'')))
    ck('local substitute public members',sorted(p.name for p in ticket.iterdir()),['meta.json','request.txt'])
    observation=js(folder/'observed.json')
    path=['/proc/self/exe','/proc/meminfo','pid=0']
    ck('checked paths',observation['paths'],path[:{91:1,92:2,93:3,0:3}[expected]])
    ck('entrance and reads',observation['entered'],[] if expected else ['station',26,True])
    ck('mock rc and PID',(observation['code'],observation['pid']),(expected,proc[0].pid))
    ck('notices',events,['stopped'] if expected else ['first','complete'])
    if expected:
        ck('reject without data',(h,js(data/'stopped.json')['ssh_rc']),(sha(b''),expected))
        ck('only empty streams and failure proof',sorted(p.name for p in data.iterdir()),['stderr.txt','stdout.txt','stopped.json'])
    else:
        for name,pin in frozen.items():ck('exact prior normal '+name,record(data/name),pin)
        f=js(data/'first.proof.json')
        t=js(data/'complete.json')
        ck('request and first exit',(f['request'],f['contract'],f['process']['rc']),(cfg['request'],cfg['contract'],0))
        ck('link and separate exits',(t['first'],t['process']['rc'],t['ssh_rc'],t['wrapper_rc']),(record(data/'first.proof.json'),0,0,0))
    say('END',case)
for case,rc in [('positive',0),('exe',91),('low',92),('duplicate',92),('missing',92),('empty',93)]:one(case,rc)
with (rec/'resource_files_bound.tsv').open('x',encoding='utf8') as f:
    print('Role','Statement','Relative','Bytes','SHA256','Lines',sep='\t',file=f)
    for p in sorted(base.rglob('*')):
        if not p.is_file():continue
        b=p.read_bytes()
        print('前提','3',p.relative_to(home),len(b),sha(b),len(b.splitlines()),sep='\t',file=f)
say('resource_files_bound.tsv',record(rec/'resource_files_bound.tsv'))
pins('after')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
