"""Run from T5: python -B -X utf8 .../check.py new_trial_name"""
import ast, sys, json, io, hashlib, csv, types, math
from pathlib import Path
from types import SimpleNamespace as NS
import numpy as np
import adapter as A
D=Path(__file__).resolve().parent
P=D/'records'/sys.argv[1]
P.mkdir(exist_ok=False)
W=Path('cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md')
SIG=Path('cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_B_WOMD.md')
T=Path('cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211/reserve_cl1067/MTR_WOMD_FORMAL_LEDGERS_20261213.tsv')
E=Path('cl436_womd_reader_implementation/k31_cl1027/cl1084_g/INPUTS_E7_DENSE.md')
M=Path('cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/work')
PROD=Path('cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/gpu0_a0016_20261209')
SCRIPT=PROD/'womd_production_s06.py'
TH=PROD/'womd_throughput_gpu0.py'
C=Path('cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/cl131_post_seed2_tools/tools/cl131')
def digest(path):
    return A.sha(path.read_bytes())
def eq(label,got,want):
    ok=got==want
    print(label,'observed',got,'expected',want,'equal',ok,flush=True)
    if not ok: raise AssertionError(label)
def negative(label,reason,fn):
    try: fn()
    except A.Reject as ex: got=str(ex)
    else: got='accepted'
    eq(label,got,reason)
for path in [W,SIG,T,E,M/'entry.py',M/'editor.py',M/'mtr_adapter.py',SCRIPT,TH,C/'common.py',
             Path('cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/derived/build_womd_inputs_r2.py'),Path('cl829_mtr_formal_training_entry/exec/label_free_throughput_20261206/womd/tools/womd_production_s07_139_20261210.py'),Path('cl829_mtr_formal_training_entry/exec/mtr08_ledgers_139_20261211/s08_r2/womd_production_s08_r2_TEMPLATE.py'),
             D/'adapter.py',D/'check.py',D/'M4.tsv',D/'M6.tsv',D/'PLAN.md']:
    print('SOURCE',path,digest(path))
eq('registration',digest(W),'291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d')
eq('signature line 8',digest(W) in SIG.read_text('utf-8-sig').splitlines()[7],True)
eq('ledger table',digest(T),'c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506')
eq('production driver',digest(SCRIPT),'c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692')
for name in ('entry.py','editor.py'):
    eq('packaged '+name,digest(M/name),digest(Path('cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work')/name))
sys.path[:0]=[str(C.parent),str(M)]
from cl131 import common
# Two unused import surfaces: no model/torch import, no upstream ledger routines.
sys.modules['cl131.ledger']=types.ModuleType('cl131.ledger')
sys.modules['mtr_adapter']=NS(make_adapter=None)
import entry
eq('source',Path(entry.__file__).resolve(),(M/'entry.py').resolve())
eq('editor',Path(entry.editor.__file__).resolve(),(M/'editor.py').resolve())
def ast_load(path,nodes,scope):
    print('ORIGINAL',path,[(n.lineno,n.end_lineno) for n in nodes])
    exec(compile(ast.Module(nodes,type_ignores=[]),str(path),'exec'),scope)
def tree(p):
    return ast.parse(p.read_text('utf-8-sig')).body
b=NS(**{k:getattr(common,k) for k in ('atomic_write_bytes','atomic_write_json','canonical_json','sha256_file','shard_key')},
     entry=entry,WORK=M,__file__=str(TH),np=np,SEED=20261006,utc=lambda:'synthetic',Refused=ValueError,
     Path=Path,io=io,hashlib=hashlib)
ast_load(TH,[n for n in tree(TH) if isinstance(n,ast.FunctionDef) and n.name in ('sha_bytes','load_window')],vars(b))
src=next(n for n in tree(SCRIPT) if isinstance(n,ast.FunctionDef) and n.name=='main').body
tail=src[next(i for i,n in enumerate(src) if ast.unparse(n)=='folder.mkdir()'):]
demo,_=entry.create_demo(P/'demo')
obj=json.loads(demo.read_text())['windows'][0]
# Two synthetic inputs, one full (31+4) with tail and one with L=0, no future.
manifest=dict(version='mtr-history-membership-1',producer='CL1114 synthetic',windows=[])
chosen=[]
ids=['synth-A','synth-B']
for j,wid in enumerate(ids):
    meta=dict(obj['meta'],window_id=wid,noise_window_index=j,dataset_name='waymo')
    with np.load(demo.parent/obj['file'],allow_pickle=False) as z:
        arrays={k:z[k] for k in z.files}
    if j:
        meta.update(cand_ids=[],slot_ids=meta['slot_ids'][:3]+[None]*29)
        for k in arrays:
            if k.startswith('cand_'): arrays[k]=arrays[k][:0]
            if k.startswith('s0_'): arrays[k][3:]=0
    file=P/(wid+'.npz')
    np.savez(file,**arrays)
    manifest['windows'].append(dict(meta=meta,file=file.name,sha256=digest(file)))
    chosen.append(dict(window_id=wid,superset_index=j+4,noise_window_index=j,n_valid=(32,3)[j],
                       L_mtr=(4,0)[j],n_actions=(156,3)[j],formal_batches=([128,28],[3])[j],
                       npz_sha256=digest(file),n1_tries=(124,0)[j]))
inp=P/'INPUT.json'
sel=P/'SELECTION.json'
digests=[common.atomic_write_json(str(inp),manifest),common.atomic_write_json(str(sel),dict(windows=chosen))]
# Binary fractions with legal (nonzero) storage roundoff. q=1 or 2 ties with 9 outside
# the NMS order's first-maximum rule. Negative x coordinates separate means from losses.
class Model:
    def forward(self,built,arrays,meta):
        n=len(built['obj_trajs'])
        traj=np.zeros((n,64,30,2),np.float32)
        traj[:,:,:,0]=np.arange(64)[None,:,None]-10
        probs=np.full((n,64),1/128,np.float32)
        probs[:,63]+=2**-22
        probs[:,9]+=1/4
        # winner differs for every edited action. Detect edits from retained rows.
        changed=(built['obj_trajs'][:,1:,0,0]!=arrays['s0_obj_trajs'][None,1:,0,0]).any(1)
        probs[np.arange(n),np.where(changed,2,1)]+=1/4
        kept=np.tile(np.array([9,11,13,17,41,62],np.int64),(n,1))
        return dict(traj=traj,probs=probs,top1=probs.argmax(1).astype(np.int16),kept_ids=kept,
                    kept_traj=traj[np.arange(n)[:,None],kept])
ident=dict(seed=b.SEED,epoch=40,run_identity='synthetic',checkpoint_sha256=A.sha(b'demo'))
for packing,size in [('formal',128),('certificate',1)]:
    folder=P/packing
    scope=dict(b=b,args=NS(inputs=P),adapter=Model(),manifest=manifest,chosen=chosen,packing=packing,
               size=size,folder=folder,digests=digests,ident=ident,io=io,ACTIONS=159,WINDOWS=2,
               __file__=str(SCRIPT),Path=Path,entry_code={},run_record={},s4b={},CKPT_SHA=ident['checkpoint_sha256'])
    ast_load(SCRIPT,tail,scope)
    receipt=dict(ident)
    for path in [folder/'HEADER.json',folder/'LEDGER.jsonl',folder/'RUN_IDENTITY.json',inp,sel]:
        receipt[path.name+'_sha256']=digest(path)
    print('fixture bindings',receipt)
    sens=packing=='certificate'
    args=(folder,inp,sel,receipt,ids)
    results=list(A.stream(*args,sensitivity=sens))
    eq('M1/3 windows',[(s['window_id'],s['n_actions'],s['packing'],s['batches']) for x,s in results],
       [('synth-A',156,packing,[1]*156 if sens else [128,28]),('synth-B',3,packing,[1]*3 if sens else [3])])
    for x,side in results:
        n=side['n_actions']
        print('SYNTHETIC only', {k:(v.shape,str(v.dtype)) for k,v in x.items()})
        r=A.primitives(x,side,np.zeros((30,2)),sensitivity=sens)
        for edited in (0,1):
            winner=1+edited
            weights=[1/128+(1/4 if i in (winner,9) else 0)+(2**-22 if i==63 else 0) for i in range(64)]
            weighted=math.fsum(w*abs(i-10) for i,w in enumerate(weights))
            xy=math.fsum(w*(i-10) for i,w in enumerate(weights))
            for field,want in dict(top=winner,switch=bool(edited),weighted_ade=weighted,
                                   minADE6=1.,best_kept=9,top_ade=10.-winner,weighted_xy=[xy,0]).items():
                eq('M2 '+packing+' '+str(edited)+' '+field,np.unique(r[field][1:] if edited else r[field][:1],
                   axis=0).tolist(),[want] if field!='weighted_xy' else [[want]*30])
    x,side=results[0]
    if sens:
        negative('M3 wrong role','ledger role',lambda:list(A.stream(*args)))
        negative('M3 sensitive scores as main','ledger role',lambda:A.primitives(x,side,np.zeros((30,2))))
    else:
        bad=dict(x,o_slot=x['o_slot'].copy())
        bad['o_slot'][1]+=1
        negative('M1 one slot','action o_slot',lambda:A.check_arrays(bad,side,manifest['windows'][0]['meta']))
        head=json.loads((folder/'HEADER.json').read_text())
        rows=[json.loads(s) for s in (folder/'LEDGER.jsonl').read_text().splitlines()]
        blob=(folder/rows[0]['file']).read_bytes()
        negative('M1 digest','shard digest',lambda:A.read_shard(blob,dict(rows[0],sha256='0'*64),manifest['windows'][0],chosen[0],head))
        negative('M1 order','ordered windows',lambda:list(A.stream(*args[:-1],ids[::-1])))
        negative('M2 swapped views','query dimensions',lambda:A.check_arrays(dict(x,traj=x['kept_traj'],kept_traj=x['traj']),side,manifest['windows'][0]['meta']))
        swapped=dict(top=9,switch=False,weighted_ade=sum(abs(i-10)*float(x['probs'][1,i]) for i in x['kept_ids'][1]),minADE6=0)
        for field,wrong in swapped.items():
            print('M2 wrong population',field,wrong,'reference',r[field][1])
            eq('M2 '+field+' accepts swapped population',wrong==r[field][1],False)
lines=W.read_text('utf-8-sig').splitlines()
def table(p):
    with p.open(encoding='utf-8-sig') as f: return list(csv.reader(f,delimiter='\t'))[1:]
m4=table(D/'M4.tsv')
def governing(line):
    return line and not line.startswith(('#','|---','| Source |','| Endpoint |','| First applicable state |','| Usable registered seeds |'))
refs=[i for i in range(259,356) if governing(lines[i-1])]
def complete(t):
    return [int(r[0]) for r in t]==refs and all(len(r)==4 and all(r) for r in t)
eq('M4 source lines',[int(r[0]) for r in m4],refs)
eq('M4 rows',complete(m4),True)
eq('M4 omissions accepted',[i for i,l in enumerate(refs) if complete(m4[:i]+m4[i+1:])],[])
quotes=[261,266,267,269,283,289,305,309,310,312,343,345,353,355]
with (P/'M5.tsv').open('x',encoding='utf-8',newline='') as o:
    o.write('行号\t原文\n')
    for i in quotes: o.write(str(i)+'\t'+lines[i-1]+'\n')
eq('M5 literal lines',[int(l) for l,t in table(P/'M5.tsv') if t==lines[int(l)-1]],quotes)
m6=table(D/'M6.tsv')
eq('M6 coverage',[r[0] for r in m6 if len(r)==6 and all(r)],
   'L06 L07 L08 CERT HEAD MENU CACHE HIST FOLD SOURCE SCALE TRAIN FIT O NOISE'.split())
for ledger,row in zip(csv.DictReader(T.read_text('utf-8-sig').splitlines(),delimiter='\t'),m6[:3]):
    eq('M6 path',row[3],ledger['host']+' '+ledger['folder'])
    print('M6 binding', {k:v for k,v in ledger.items() if k.endswith('_sha256') or k in ('seed','run_identity','run_log_text')})
print('CL1114 M1-M6 SYNTHETIC AND DOCUMENT STRUCTURE PASS')
