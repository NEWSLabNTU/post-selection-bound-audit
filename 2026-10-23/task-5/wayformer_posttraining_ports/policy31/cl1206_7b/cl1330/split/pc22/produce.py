"""PC-only synthetic writer. No arguments other than a fresh run identifier."""
import csv, io, json, os, sys, hashlib, time, re
from pathlib import Path
D=Path(__file__).resolve().parent
T5=D.parents[5]
if not (T5/'cl1306_keyan10').is_dir():
    raise ValueError('workspace')
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
sys.path[:0]=[str(D),str(D.parent)]
import split as s, synthetic101 as syn, receive as rx
from receive import require as ok, digest as H, ref, write_once, encode

def prepare(out):
    tree=T5/'cl1306_keyan10/nuplan/TREE.tsv'
    ok(H(tree.read_bytes())=='0b50e750647e09514b75fc96e7b72148fa2321239f4a8d7790bb797fbd350c83','tree')
    keep=set((x+'.py') for x in ('census','forward142','control04','prechecks_r2','r6_scope',
        'controls_r5','production_ledger_r3','production_ledger_r6','wfledger/__init__',
        'wfledger/adapter','wfledger/preflight','wfledger/ledger','wfledger/storage','wfledger/history'))
    local=out/'modules'
    local.mkdir()
    (local/'wfledger').mkdir()
    pins={}
    for r in csv.DictReader(io.StringIO(tree.read_text(encoding='utf-8-sig')),delimiter='\t'):
        name=r['relative_to_code']
        if name in keep:
            source=Path(r['candidate_on_PC'])
            ok(T5 in source.resolve().parents and source.suffix=='.py','source')
            raw=source.read_bytes()
            ok(H(raw)==r['sha256'],'code')
            write_once(local/name,raw)
            pins[name]=H(raw)
    ok(set(pins)==keep,'modules')
    write_once(out/'modules.json',encode(pins))
    sys.path.insert(0,str(local))
    return pins

class Ctx:
    def __init__(self,root):
        self.root=root
    def read(self,p):
        x=Path(p['path'])
        ok(self.root in x.resolve().parents,'foreign path')
        return rx.checked(x,p['sha256'])
    def save(self,k,data):
        out=self.root/(k+'.json')
        write_once(out,encode(data))
        return ref(out)

def lock(root,cache_sha,index):
    import forward142
    ctx=Ctx(root)
    common=ctx.save('common_windows',[r['key'] for r in index['windows']])
    p=dict(common=common,windows=len(index['windows']),cache_sha256=cache_sha)
    p['preflight']=forward142.lock_controls(ctx,p)
    return p

def run(out):
    start=time.monotonic()
    pins=prepare(out)
    import torch, numpy as np
    import census,control04,production_ledger_r6 as prod
    from wfledger import history as hist
    from wfledger.adapter import WayformerAdapter
    from wfledger.ledger import Ledger
    torch.set_num_threads(1)
    def log(event,**data):
        print(json.dumps(dict(pc_only=True,elapsed_s=round(time.monotonic()-start,3),
                              event=event,**data)),flush=True)
    log('init',torch=torch.__version__,numpy=np.__version__,python=sys.version,code=s.canonical_hash(pins))
    a,b=out/'a',out/'b'
    a.mkdir()
    b.mkdir()
    x,y,z=syn.census_inputs(census)
    stats=s.compare241(census,x,y,z)
    ok(stats['bits_checked']==3030 and stats['autobot_keys_checked']==101,'compare')
    compare=Ctx(a).save('comparison',stats)
    bindings={key:H(('MOCK/'+key).encode()) for key in ('h5_sha256','projection_sha256','source_sha256')}
    bindings['window_manifest_sha256']=s.phase_hash([k for i,k,n,l in syn.rows()])
    sha=hist.save_cache(a/'cache',syn.windows(np,hist),bindings)
    index=hist.load_cache_index(a/'cache',sha)
    pa=dict(lock(a,sha,index),actions=10952,comparison=compare)
    pp=s.project_pin(pa,index)
    manifest=s.cache_members(index,sha)
    inventory=s.canonical_hash(pins)
    prefix={k:H(('MOCK/'+k).encode()) for k in s.PHASES[:2]}
    prefix['project']=s.canonical_hash(pp)
    tag=H(b'PC-SYNTHETIC-ONLY/NO-AUTHORITY')
    link=s.handoff_link(tag,inventory,'project',prefix['project'],pp,manifest,[])
    def verify():
        ix=hist.load_cache_index(b/'cache',sha)
        temp=lock(b,sha,ix)
        pb=s.projection142(ix,sha,pp,temp['common'],temp['preflight'])
        write_once(b/'local.json',encode(pb))
        return s.cache_members(ix,sha)
    wire=io.BytesIO()
    rx.frame(a,wire,'project',manifest)
    wire.seek(0)
    ack=rx.accept(b,wire,'project',manifest,s.canonical_hash(manifest),512<<20,
                  s.handoff_link(tag,inventory,'project',prefix['project'],pp,manifest,[]),link,verify)
    wire.close()
    rx.accepted(b,'project',ack)
    pb=json.loads((b/'local.json').read_bytes())
    ok(len(json.loads((b/'SPEED_WINDOWS.json').read_bytes()))==100,'speed rows')
    write_once(out/'project.json',encode(dict(tag=tag,inventory=inventory,prefix=prefix,
                         project=pp,a=pa,ack=ack,comparison=stats)))
    log('history',comparison=stats,ack=ack,cache=sha,control=pp['preflight_sha256'])
    class Probe(torch.nn.Module):
        """Position-sensitive analytic CPU stand-in. No trained parameters."""
        def __init__(self,j):
            super().__init__()
            self.agents_positional_embedding=torch.nn.Parameter(torch.arange(33.).reshape(1,1,33,1))
            self.j=j
        def _forward(self,history):
            v=history['agents_in'][:,-1,:,0]
            coeff=self.agents_positional_embedding[0,0,1:,0]
            value=(v*coeff).sum(dim=1)/1024+self.j
            xy=value[:,None,None,None].expand(-1,6,60,5).clone()
            xy[:,:,:,1:]=0
            return dict(predicted_trajectory=xy,predicted_probability=torch.arange(6.).expand(len(v),-1))
    for j,seed in enumerate(s.SEEDS):
        name='s'+str(seed)
        checkpoint=b/(name+'.synthetic')
        write_once(checkpoint,encode(dict(synthetic=True,offset=j)))
        model=WayformerAdapter(Probe(j),dict(model='PC_SYNTHETIC_PROBE',seed=seed,
                             checkpoint_sha256=ref(checkpoint)['sha256']),'cpu')
        ctl=b/(name+'.controls.json')
        control04.run04(b/'cache',sha,model,pb['preflight'],ctl,checkpoint)
        spec=dict(ref(ctl),input_preflight=pb['preflight'])
        evidence=json.loads(ctl.read_bytes())
        log('control',seed=seed,orders=len(evidence['details']),repeats=len(evidence['repeat']),
            control=spec['sha256'])
        ix=prod.write_packing(b/'cache',sha,model,spec,b/name,'formal',inventory)
        ledger=Ledger(b/name,ix)
        ok(sum(len(r['actions']) for r in ledger.windows)==10952,'actions')
        ok(sum(r['batches']==[[0,128],[128,156]] for r in ledger.windows)==25,'tail')
        for row in ledger.windows:
            ledger.read_predictions(row)
        files,membermap=rx.seed_evidence(b,seed,index,sha)
        remote=dict(seed=seed,gpu='SYNTH_CPU_ONLY',model=model.identity,**rx.seed_refs(b,seed))
        remote['controls']=spec
        remote.update({k:pb[k] for k in ('common','cache_sha256','actions','windows')})
        write_once(out/(name+'.json'),encode(dict(pins=files,remote=remote,
                   members=s.canonical_hash(membermap),done=s.canonical_hash(remote))))
        log('ledger',seed=seed,files=len(membermap),index=ix,actions=10952)
    log('produced')

if __name__=='__main__':
    ok(len(sys.argv)==2 and re.fullmatch('run[0-9]{2}',sys.argv[1]),'PC root')
    path=D/sys.argv[1]
    path.mkdir()
    run(path)
