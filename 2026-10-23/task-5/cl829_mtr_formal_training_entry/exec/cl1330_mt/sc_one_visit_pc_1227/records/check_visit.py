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
import traceback,subprocess,time
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
refs={"315":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md","b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d"],"1226":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227_r2.md","cda05daec3f06fc9a05c12d8736c72285211e865aba463a227414f7f5cf5e9cf"],"1427":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\PLAN_SAME_SCOPE_27.md","8c00c529ec6eb2fd9717e1781468a22009b1e125557c402ce817d2f8b623bbfc"],"1428":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\CLAIMS_PLAN_SAME_SCOPE_27.txt","d3ecce0ff0c3f66efa2790bf2866c859e6735082d3b0aeb643d237235ed1ee76"],"1430":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\records\\check_first27.txt","e73880a18b8ba046b943b6f22b39b968bfa93e2abb6a60d206e0b40c8c6277b6"],"1439":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\records\\check_table27.txt","bca864f9e21bf29f6ab4656585d7d9e8f3d970d7389b5e75faddb7b2e2b5faa5"],"1500":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md","8a34cd55e4d7b579a3ba48341664cd8ab76e2aae6522a3d3098b601dbc102cb2"],"1501":["cl_mainline_threeway_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.txt","859b9c7afdcd618948f9c5ae73236d3cc2cb2a0de48c6e495f495b56d0de2ecf"],"1502":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md","26e837440a751b85ff98711fb589431451b3923f36dab0d5f4cc4611092b2115"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1600":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64"],"1601":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"],"1620":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_admin.py","fd0596c14af5c859d0b1add04f222df6a8b68f2c83d9c0cc094c0c5db48fe42c"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1622":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\pinned_math.py","13818484865d6755cd698ceb30d3d316a54875e345fd7e53127d59120c92fa24"],"1623":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\source_cg.py","5c2e3e3900cab40e9347c0ec10cab0693a4312063465bbd57977a32fa0eb577b"],"1624":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_first.py","6806c32c5e4716c841a0f3b74959ab0f0d40dc2e1676bee1459952257e515402"],"1633":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_admin.py","db99419c68457be76f8102546ed64fca240da3bb9b87985e46ab60ce6bd3edc2"],"1636":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\borrowed.py","f5a841fe13d28e95205290b58dc42cd006c045bdfc1f30ac7ed35b91b7dc991b"],"1637":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py","129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005"],"1638":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"],"1641":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1642":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"1643":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive.py","53c521d031193d04ef8ea1c8ffd0bed2a17b3c39627a80c1841259f905c323ca"],"1644":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\mock_visit.py","b76a1e8bf323dba627907df5f32a169f16816907e05f0bdf39f66be61882416c"]}
def pins(stage):
    for code,(path,h) in refs.items():ck(stage+' '+code,sha((root/path).read_bytes()),h)
    for k,h in zip(('PLAN_VISIT_27.md','CLAIMS_PLAN_VISIT_27.txt'),sys.argv[2:4]):ck(stage+' '+k,sha((home/k).read_bytes()),h)
ck('arguments',len(sys.argv),4)
pins('before')
claims=(home/'CLAIMS_PLAN_VISIT_27.txt').read_text(encoding='utf-8-sig').splitlines()
ck('plan last',claims[-1],'RESULT: PASS')
ck('signed plan',any(sys.argv[2] in r.lower() for r in claims),True)
for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ[k]='1'
os.environ['CUDA_VISIBLE_DEVICES']=''
import numpy as np
sys.path[:0]=[str(home),str(rec)]
import visit_receive as R
import mock_visit as F
base=rec/'standins'
base.mkdir()
request=R.REQUEST.read_bytes()
say('local runtime',sys.executable,sys.version,np.__version__)
def as_json(p):return json.loads(p.read_bytes())
def status(key,found,expected):
    ck(key,found,expected)
def equal(key,x,y):
    a,b=R.wire(x),R.wire(y)
    ck(key,sha(a),sha(b))
def frames(data):
    seq=[]
    while data:
        h,t=data.split(b'\n',1)
        magic,size,pin=h.split(b' ')
        raw,t=t[:int(size)],t[int(size):]
        ck('frame',(magic,sha(raw),t[:1]),(b'SC27',pin.decode(),b'\n'))
        seq.append(json.loads(raw))
        data=t[1:]
    return seq

def direct(case,first,tail,private):
    i=np.arange(16)
    own=i<(4 if case=='small' else 15)
    on=own&(i>0)
    G=np.random.Generator(np.random.PCG64(20261115)).integers(0,16,(20000,16))
    z=9.*(i-6)*on
    if case=='zero':z[0]=-1.
    def expectation(x,m):
        mass=m[G].sum(1)
        y=(x*m)[G].sum(1)/mass
        return dict(n=int(m.sum()),point=float(x[m].mean()),A95=[float(v) for v in np.quantile(y,[.025,.975])],missing=None)
    r=expectation(z,np.ones(16,bool))
    equal('S-CG direct all', [first['point'],first['ordinary95']],[r['point'],r['A95']])
    ck('W2 and control',(first['verified_W2_cells'],first['same_route_W2']),(12,True))
    ck('closed count and identity',[(x['cg_closed'],x['identity']) for x in first['source']],
       [(int(case!='zero'),'first-acceptance-only' if case in ('zero','tie') else 'first-acceptance+closed')]*3)
    if tail is None:return
    ck('native H',([x['existing95'] for x in tail['H']['seed']],tail['H']['joint_mean'],tail['H']['joint95']),
       ([[103.+j,114.+j] for j in range(3)],111.,None))
    ck('missing',tail['missing'],{'M1':[20261008]} if case=='nine' else {})
    ck('donor support names',sorted(tail['donor']),['all','own'])
    for label,m in [('all',np.ones(16,bool)),('own',own)]:
        q=tail['by_support'][label]
        if m.sum()<=4:
            ck('small suppressed',(q,tail['donor'][label]),({'n':4},{'n':4}))
            continue
        ck('coverage '+label,q['coverage'],9 if case=='nine' else 10)
        x=expectation(z,m)
        equal('ordinary pair '+label,[q['pairs']['CG|F0']['point'],q['pairs']['CG|F0']['ordinary95']],[x['point'],x['A95']])
        cg=own if case=='zero' else on
        ck('recorded decisions '+label,[row['acted'] for row in q['counts']],
           [{'S|F0':int(own.sum()),'CG|F0':int(cg.sum()),'N6|F0':int(on.sum())}]*3)
        # Each pair differs by (1,2,3)*(i+1) on i=1..14. 2*(2+...+15) = 238.
        v=expectation(2.*(i+1)*on,m)
        equal('donor draw with multiplicity '+label,tail['donor'][label],v)
        if case!='small':
            ck('donor hand point '+label,tail['donor'][label]['point'],238./(16 if label=='all' else 15))
        d=private['donor'][label]
        ck('independence '+label,(d['independent_S'],d['independent_Sdonor']),
           ('matched_original_point' if label=='all' else 'not_evidenced','not_evidenced'))
        ck('no additional output fields '+label,sorted(tail['donor'][label]),['A95','missing','n','point'])
def offline(raw,c,pc,policy):
    prefix=raw.split(b'\n',2)
    body=prefix[1]
    obj=json.loads(body)
    obj['release']='0'*64
    b=F.wire(obj)
    wrong=b'SC27 %d %s\n'%(len(b),sha(b).encode())+b+b'\n'
    corrupt=prefix[0]+b'\n'+body[:-1]+b'!\n'
    for tag,v,reason in [('wrong',wrong,'binding'),('corrupt',corrupt,'frame')]:
        p=base/(tag+'.synthetic')
        with p.open('xb') as f:f.write(v)
        recvr=R.Receiver(pc,c,policy,lambda *s:None)
        observed='accepted'
        try:recvr.receive(p.read_bytes())
        except ValueError as e:observed=str(e)
        ck('saved '+tag, (observed,recvr.step,recvr.first,sha(p.read_bytes())),(reason,0,None,sha(v)))

def one(case,remote,kinds,why=None):
    say('BEGIN',case)
    folder=base/case
    folder.mkdir()
    pc,w,c=R.components()
    pc.PUBLIC=folder/'public'
    pc.PUBLIC.mkdir()
    pc.PRIVATE=folder/'custody'
    pc.PRIVATE.mkdir()
    pc.TARGET=pc.PRIVATE/'packet'
    def mock_inspection(*paths):
        for p in paths:
            if p.resolve()!=p or not p.exists() or p!=pc.PRIVATE and pc.PRIVATE not in p.parents:raise RuntimeError('test root')
            pc.verify_acl(dict(owner=pc.SID,me=pc.SID,aces=[dict(who=pc.SID,type=0,right=2032127,prop=0,
                          inherit=3 if p.is_dir() else 0)]),p.is_dir())
        return len(paths)
    pc.inspect=mock_inspection
    events=[]
    procs=[]
    def spawn(unused,**kwargs):
        # Actual process exit, local stand-in only. The wrapper builds its unmodified command list.
        if procs or kwargs['shell'] is not False:raise RuntimeError('second call')
        q=subprocess.Popen([sys.executable,'-IB','-X','utf8',str(rec/'mock_visit.py'),str(folder),case],**kwargs)
        procs.append(q)
        return q
    def emit(*args):
        events.append(args)
        if args[0]=='first' and case=='positive' and procs[0].poll() is None:
            with (folder/'ack').open('xb') as handle:handle.write(b'read back while blocked')
    g=F.station_source(request)
    _,policy=F.sample(g,case)
    recv=R.Receiver(pc,c,policy,emit)
    result=recv.execute(w,spawn)
    target=pc.TARGET
    audit=pc.PUBLIC/('0001_'+pc.HOST)
    raw=(target/'stdout.txt').read_bytes()
    err=(target/'stderr.txt').read_bytes()
    meta=as_json(audit/'meta.json')
    saved=as_json(pc.PUBLIC/'index.jsonl')
    say('first evidence',case,'error tag',repr(recv.failed),'events',events,'wrapper',meta)
    ck('process and port',(len(procs),recv.rc,procs[0].poll(),meta['rc'],result),(1,remote,remote,remote,int(remote!=0)))
    ck('wrapper index matches',saved,meta)
    ck('public has only request and meta',sorted(p.name for p in audit.iterdir()),['meta.json','request.txt'])
    ck('streams',(meta['stdout_sha256'],meta['stderr_sha256'],len(err)),(sha(raw),sha(err),0))
    mock=as_json(folder/'mock.json')
    ck('standin process',(mock['supervisor'],mock['rc']),(procs[0].pid,0 if case=='ssh' else remote))
    ck('sealed opens',mock['sealed'],0 if case in ('front','ambiguous') else 9)
    ck('all opens',mock['reads'],9 if case=='front' else 15 if case=='ambiguous' else 25 if remote==81 else 26)
    if case=='front':ck('no vector lookup',mock['locates'],0)
    seq=frames(raw)
    ck('phases',[x['kind'] for x in seq],kinds)
    if why is not None:
        proof=seq[-1]['process']
        ck('stage reason and no value',(proof['rc'],proof['stderr'],seq[-1]['payload']),(73,sha(why.encode()),None))
    first_ok=kinds[0]=='first'
    ck('files',( (target/'first.json').exists(),(target/'first.proof.json').exists(),(target/'tail.json').exists(),
                (target/'complete.json').exists(),(target/'stopped.json').exists()),(first_ok,first_ok,remote==0,remote==0,remote!=0))
    ck('administrative notices',[v[0] for v in events],(['first'] if first_ok else [])+['complete' if not remote else 'stopped'])
    if first_ok:
        proof=as_json(target/'first.proof.json')
        row=as_json(target/'first.json')
        ck('first durable',(proof['member'],proof['frame'],proof['process']['rc'],proof['process']['pid']!=mock['supervisor']),
                        (sha((target/'first.json').read_bytes()),sha(raw[:proof['length']]),0,True))
        ck('timestamp and ticket',(proof['ticket'],proof['request'],len(proof['custody']['files'])),
                                  (audit.name,c['request'],25))
        if not remote:
            t=as_json(target/'complete.json')
            ck('separate exits',(t['ssh_rc'],t['wrapper_rc'],t['process']['rc'],t['first'],t['tail']),
                (0,0,0,sha((target/'first.proof.json').read_bytes()),sha((target/'tail.json').read_bytes())))
        direct(case,row,as_json(target/'tail.json') if not remote else None,seq[-1]['payload']['tables'] if not remote else None)
    if remote:ck('real rc retained',as_json(target/'stopped.json')['ssh_rc'],remote)
    if case=='positive':
        ck('independent block observed',mock['block_verified'],True)
        offline(raw,c,pc,policy)
    say('END',case)

for case in ('positive','zero','tie','small','nine'):one(case,0,['first','tail'])
for case in ('front','ambiguous'):one(case,83,['front-aborted'])
for case,reason in [('operand','source-CG'),('swapped','closed'),('control','same-route-W2'),('w2','W2-bits'),('mask','stage-error')]:
    one(case,81,['first-failed'],reason)
for case,reason in [('H','H-identity'),('donor','stage-error')]:one(case,82,['first','tail-failed'],reason)
one('ssh',87,['first','tail'])
pins('after')
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
