"""Private replay. Input keys, model rows and layer contents never leave this process."""
from pathlib import Path
import json,sys,os,socket,hashlib,time,stat
import numpy as np
from instrument import need
from targetrow import selected_rows,one,stable,sha
from bound import ORIG,HOME,REQUEST,OWNER,save,read,enc
D=Path(__file__).resolve().parent
T=HOME/'mtr_formal_241/throughput06_20261206'
A=Path('/var/tmp/thsxw_mtr_womd07_139_20261210')
ROOTS={'06':(T/'inputs_full_s06_20261209',HOME/'cl1284_mtr06_gpu0/formal',HOME/'cl1286_mtr06_gpu0/certificate'),
       '07':(A/'full_inputs',Path('/var/tmp/MT139-CL1311-07-a01/formal'),HOME/'MT139-CL1311-07-a01/cold/certificate')}
PINS={
'06':('5ec9dee6261216dd14d8afc7480222e1399d5c732b7aadbf209a1eb322b37e55','0469664ce58e8d1e0da2c26bf5000a16197523a2806b16a5f8e9a36cceb1e627','26c1329a47323bee18f5e0e851b559908d05c3fdcdef43bf65fc7b2d8ec82f3c'),
'07':('6606b0b9cf64fe9ac96fdbd87ed5e11ba2427e4354107f4758f7f8f916c6cb9a','6579ddf1fcc1b3ffbf1a94e54ddaf232f0650fed2deda7cea6c4e115942392f1','2600f18d302c6e8f45217c0b1d5fa29ec7479b36555f63afcda17b82e87a9c4c')}
def verify_previous(seed):
    r=HOME/('MT_CL1330_DIAG_'+seed)
    a,b,c=PINS[seed]
    s=json.loads(read(r/'START',a))
    v=json.loads(read(r/'CLOSED',b))
    need(s['seed']==seed and s['owner']==OWNER and s['request']==REQUEST)
    need(v['start']==a and v['private_sha']==c and v['previous']==s['previous']==ORIG[seed][-1])
    need(v['counts']['targets']==v['counts']['groups']==3)
    if seed=='07':
        read(r/'HOLD','b98b799a64d4c0bc1b589f4c7b443dbd8c95f9862f604fb613e937d6aaa3eaf7')
        read(r/'EXIT','97b912eb4a61df5f806ca6239dde3e1a4f51ad20aced1642cbb83dc510a5fa6b')
    else:need(read(r/'EXIT')==b'0\n' and not os.path.lexists(r/'HOLD'))
    return r/'TARGETS',c
def targets(p,pin):
    need(p.stat().st_mode&0o777==0o400)
    cases=json.loads(read(p,pin))
    need(len(cases)==3)
    rules=set();seen=set()
    for k,start,end,rows in cases:
        need(0<=k<5858 and (k,start) not in seen and len(rows)==1)
        seen.add((k,start))
        ((i,a),)=rows
        need(start<=i<end<=start+128 and start%128==0 and len(a['roles'])==1)
        rules.update(a['roles'])
    need(rules=={0,1,2})
    return cases
def previous(seed):
    _,_,dest,item,_,auth,proof=ORIG[seed]
    prev=HOME/dest
    z=json.loads(read(prev/item,proof))
    need(z['authority']==auth and z['release'] is False)
    return json.loads(read(prev/'fingerprints',z['fingerprints']))
def tables(seed,fps):
    inp,F,C=ROOTS[seed]
    def exact(p):return stable(p,fps[str(p)])
    items,chosen=[json.loads(exact(inp/n))['windows'] for n in ('INPUT.json','SELECTION.json')]
    arms=[]
    for root,role in ((F,'formal'),(C,'certificate')):
        r=json.loads(exact(root/'RUN_IDENTITY.json'))
        h=json.loads(exact(root/'HEADER.json'))
        ledger=exact(root/'LEDGER.jsonl').splitlines()
        need(len(ledger)==len(items)==len(chosen)==5858 and h['packing']==role)
        need(h['model']==r['model'] and h['model']['seed']==int('202610'+seed))
        need(h['model']['matmul_precision']=='highest' and r['s4b']['verdict']=='pass')
        need(h['cache_header_sha256']==r['input_sha256']==fps[str(inp/'INPUT.json')])
        need(r['selection_sha256']==fps[str(inp/'SELECTION.json')])
        arms.append((root,r,h,ledger))
    need(arms[0][1]['model']==arms[1][1]['model'])
    return items,chosen,arms
def model(seed,arms):
    need(os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')!='1')
    if seed=='06':
        need(Path.cwd()==T and Path(sys.executable)==HOME/'cl870_mtr_5090_short/venv/bin/python')
        sys.path.insert(0,str(T/'code/derived'))
        import womd_throughput_gpu0 as b,build06
        adapter,ident,code,record=build06.build06(b)
    else:
        need(Path.cwd()==A and Path(sys.executable)==A/'runtime/bin/python')
        sys.path.insert(0,str(A))
        import production_s07 as prod,construct
        b=prod.b
        adapter,ident,code,record=construct.build07(prod)
        t=b.torch
        t.use_deterministic_algorithms(True)
        t.backends.cudnn.benchmark=False
        t.backends.cuda.matmul.allow_tf32=False
        t.backends.cudnn.allow_tf32=False
        t.set_float32_matmul_precision('highest')
        ident['matmul_precision']='highest'
    for _,r,h,_ in arms:
        need(ident==r['model'] and code==r['training_entry'] and record==r['training_record'])
        for p in [Path(b.__file__),b.WORK/'entry.py',b.WORK/'editor.py',b.WORK/'mtr_adapter.py']:
            need(sha(p.read_bytes())==h['code'][p.name])
        if seed=='07':need(sha(Path(prod.__file__).read_bytes())==h['code']['production_s07.py'])
    return b,adapter
def high(t):
    need((t.get_float32_matmul_precision(),t.backends.cuda.matmul.allow_tf32,t.backends.cudnn.allow_tf32,
          t.are_deterministic_algorithms_enabled(),t.backends.cudnn.benchmark)==('highest',False,False,True,False))
    need((str(t.__version__),t.version.cuda)==('2.11.0+cu128','12.8'))
def extract_arm(root,ledger,k,w,windows,fingerprint):
    # One verified whole-file read. Retain only the selected actions and their identity checks.
    line=json.loads(ledger[k])
    name='w/'+sha(w['window_id'].encode())[:24]+'.npz'
    need(line['file']==name and line['window_id']==w['window_id'] and line['n_actions']==w['n_actions'])
    path=root/name
    need(fingerprint[str(path)]==line['sha256'])
    ids=[r[2] for r in windows]
    values,side=selected_rows(stable(path,line['sha256']),w['n_actions'],ids)
    common={key:side[key] for key in ('window_id','input_sha256','packing','seed','checkpoint_sha256','batches')}
    result={}
    for first,end,i in windows:
        identity={key:{j:side[key][j] for j in range(first,end)} for key in ('post_ids','tensor_sha256')}
        result[i]=(values[i],dict(common,**identity))
    return result

def execute(seed,token,check):
    need(seed=='06')
    inp,F,C=ROOTS[seed]
    fingerprint=previous(seed)
    items,chosen,arms=tables(seed,fingerprint)
    cases=targets(*verify_previous(seed))
    by_window={}
    for k,first,last,rows in cases:
        by_window.setdefault(k,[]).append((first,last,rows[0][0]))
    # Discard unselected metadata only after the original table and digest checks.
    items={k:items[k] for k in by_window}
    chosen={k:chosen[k] for k in by_window}
    arms=[(root,r,h,{k:ledger[k] for k in by_window}) for root,r,h,ledger in arms]
    check()
    b,adapter=model(seed,arms)
    high(b.torch)
    records=[];cache={}
    for ordinal,(k,start,end,rows) in enumerate(cases):
        ((index,key),)=rows
        item,w=items[k],chosen[k]
        check()
        if k not in cache:
            meta,arrays,h,_=b.load_window(inp,item)
            need(meta['window_id']==w['window_id'] and h==item['sha256']==w['npz_sha256'])
            picks=[extract_arm(root,ledger,k,w,by_window[k],fingerprint) for root,r,head,ledger in arms]
            cache[k]=meta,arrays,picks
        meta,arrays,picks=cache[k]
        n=w['n_actions']
        stored=[arm.pop(index) for arm in picks]
        need(w['formal_batches']==[min(128,n-j) for j in range(0,n,128)])
        for (_,side),(_,r,head,_) in zip(stored,arms):
            need(side['window_id']==w['window_id'] and side['input_sha256']==item['sha256'])
            need(side['packing']==head['packing'] and side['seed']==int('202610'+seed))
            need(side['checkpoint_sha256']==r['model']['checkpoint_sha256'])
            need(side['batches']==(w['formal_batches'] if head['packing']=='formal' else [1]*n))
        def phase(which):
            check();high(b.torch)
            save(D,str(ordinal)+'_'+which,dict(start=token,time=time.time_ns()))
        z=one(b,adapter,arrays,meta,start,end,index,key,stored,phase)
        high(b.torch)
        records.append(dict(role=key['roles'][0],**z))
        if not picks[0]:
            need(not picks[1])
            del cache[k]
        del stored,side,meta,arrays,picks
    need(not cache)
    check()
    return records

