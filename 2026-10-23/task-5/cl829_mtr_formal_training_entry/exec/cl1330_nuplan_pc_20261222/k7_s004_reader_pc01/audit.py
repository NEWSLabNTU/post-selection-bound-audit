"""Input is a single private S004 output stream. No logging or detail persistence."""
import os, sys, stat, io, re, json, hashlib, socket
from types import SimpleNamespace
from contextlib import ExitStack

TAGS=('alone_vs_first_in_natural_batch','alone_vs_last_in_batch','first_vs_last_in_batch')
GRID_API=SimpleNamespace(fine=fine,fine_rows=fine_rows,ade_grid=ade_grid,GRID=GRID,FINE=FINE,upward=upward)
def digest(b):return hashlib.sha256(b).hexdigest()
def packed(x):return json.dumps(x,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':')).encode()
def need(value):
    if not value:raise ValueError()
def unique(pairs):
    d=dict(pairs);need(len(d)==len(pairs));return d
def decode(raw):return json.loads(raw.decode('utf8'),object_pairs_hook=unique)
def hex64(x):return isinstance(x,str) and re.fullmatch('[0-9a-f]{64}',x) is not None
def project(h):
    def take(x,keys):return {k:x[k] for k in keys.split()}
    v=take(h,'job_sha256 scientific_ledger ledger_jsonl_sha256 cache_header_sha256 kind packing batch_size order strict_determinism')
    v['flags']=take(h['flags'],'mode device_name matmul_precision deterministic_algorithms cudnn_benchmark')
    v['model']=take(h['model'],'seed checkpoint_sha256 checkpoint_epoch run_id weights_spec_sha256 formal_config_sha256 a1_eval_config_sha256 intention_points_sha256 required_process_env torch')
    v['code']=take(h['code'],'ledger_4090_s07_pc.py')
    return v

def side_check(s,wid):
    need(s['window_id']==wid and s['n_actions']==3 and s['seed']==20261007 and
         s['checkpoint_sha256']==MODEL['checkpoint_sha256'] and s['strict'] is False
         and s['packing']=='formal' and s['batch_size']==128)
    slots,c=s['slot_ids'],s['cand_ids']
    n=sum(v is not None for v in slots)
    need(len(slots)==32 and n>=1 and (not c or n==32))
    size=min(128,1+(n-1)*(1+len(c)))
    need(s['packings']==['alone','first of %d'%size,'last of %d'%size])
    hashes=s['tensor_sha256']
    need(len(hashes)==3 and hex64(hashes[0]) and hashes==[hashes[0]]*3)

def counts():
    return dict(windows=0,queries=0,top_windows=0,kept_windows=0,kept_queries=0,top_outside_windows=0)

def accumulate(x,totals,high):
    details=x['queries']
    for k,key in enumerate(('above_0.1mm','above_1mm')):
        hits=[q for q in details if not k or q['over_1mm']]
        need([m[k] for m in x['mask']]==[bool(hits),bool(hits),False])
        t=totals[key]
        t['windows']+=int(bool(hits))
        t['queries']+=len(hits)
        winner=any(q['winner'] for q in hits)
        t['top_windows']+=int(winner)
        t['top_outside_windows']+=int(winner and x['top_outside'])
        t['kept_windows']+=int(any(q['kept'] for q in hits))
        t['kept_queries']+=sum(q['kept'] for q in hits)
    a=x['coefficients']
    totals['unequal_mass']+=int(a['mass_units_2neg149']!=0)
    totals['top_outside']+=int(x['top_outside'])
    for key in ('top_mm','six_mm','all_mm','A_forward_mm','A_reverse_mm','A_mm','B'):
        high[key]=max(high.get(key,0.),a[key])
    for key,value in [('top_peak_m',x['top_peak_m']),('six_peak_m',x['six_peak_m']),('all_peak_m',max(x['max_xyz_m']))]:
        high[key]=max(high.get(key,0.),value)

def audit(read,pins):
    stage='header'
    try:
        raw=read('HEADER.json')
        need(digest(raw)==pins['header'])
        h=decode(raw)
        stage='identity'
        need(digest(packed(project(h)))==pins['projection'])
        need(h['version']=='mtr-query-ledger-1' and h['ledger_jsonl_sha256']==pins['ledger'])
        for part,fields in ((h,HEADER),(h['model'],MODEL),(h['flags'],FLAGS),(h['code'],CODE)):
            need(packed({k:part[k] for k in fields})==packed(fields))
        stage='ledger'
        listing=read('LEDGER.jsonl')
        need(digest(listing)==pins['ledger'])
        rows=[decode(line) for line in listing.splitlines()]
        stage='order'
        ids=[r['window_id'] for r in rows]
        need(h['window_order']==ids and len(set(ids))==len(ids)==pins['windows'])
        names=set()
        for r in rows:
            name='w/'+digest(r['window_id'].encode('utf8'))[:24]+'.npz'
            need(set(r)=={'window_id','n_actions','file','sha256'} and r['file']==name
                 and name not in names and r['n_actions']==3 and hex64(r['sha256']))
            names.add(name)
        cmp={tag:blank() for tag in TAGS}
        totals={'above_0.1mm':counts(),'above_1mm':counts(),'unequal_mass':0,'top_outside':0}
        high={}
        for r in rows:
            stage='shard'
            buf=read(r['file'])
            need(digest(buf)==r['sha256'])
            stage='array_members'
            with np.load(io.BytesIO(buf),allow_pickle=False) as z:
                need(len(z.files)==6 and set(z.files)==set(KEYS)|{'side_json'})
                data={k:z[k] for k in KEYS}
                meta=z['side_json']
            stage='packing_or_tensor'
            need(meta.dtype==np.uint8 and meta.ndim==1)
            side_check(decode(meta.tobytes()),r['window_id'])
            stage='five_fields'
            validate_prediction(data,3)
            stage='rotation_or_selection'
            x=examine(data,GRID_API)
            stage='comparisons'
            views=[{k:data[k][i:i+1] for k in KEYS} for i in range(3)]
            for tag,(i,j) in zip(TAGS,((0,1),(0,2),(1,2))):
                add(cmp[tag],views[i],views[j],None)
            accumulate(x,totals,high)
            del x,views,data,meta,buf
        stage='aggregate'
        for t in cmp.values():need(t.pop('top1_change_margins')==[])
        need(packed(cmp)==packed(pins['comparisons']))
        need(all(totals[k]['windows']==cmp[TAGS[0]][k] for k in ('above_0.1mm','above_1mm')))
        return dict(match=True,windows=len(rows),comparisons=cmp,counts=totals,upper=high)
    except Exception:
        return dict(match=False,error=stage)

def station():
    need(socket.gethostname()=='newslab-118-server' and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(sys.executable==PYTHON and sys.flags.isolated and sys.dont_write_bytecode)
    with ExitStack() as stack:
        def directory(name,parent=None):
            fd=os.open(name,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY,dir_fd=parent)
            stack.callback(os.close,fd)
            return fd
        root=directory('/')
        for name in ROOT.split('/')[1:]:root=directory(name,root)
        sub=None
        def read(name):
            nonlocal sub
            base=root
            if name not in ('HEADER.json','LEDGER.jsonl'):
                need(re.fullmatch(r'w/[0-9a-f]{24}\.npz',name))
                if sub is None:sub=directory('w',root)
                base,name=sub,name[2:]
            fd=os.open(name,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK,dir_fd=base)
            with os.fdopen(fd,'rb') as f:
                st=os.fstat(fd)
                need(stat.S_ISREG(st.st_mode) and st.st_nlink==1)
                b=f.read()
                need(len(b)==st.st_size)
                return b
        return audit(read,PINS)

if __name__=='__main__':
    try:answer=station()
    except Exception:answer=dict(match=False,error='station')
    print(packed(answer).decode('ascii'),flush=True)
    sys.exit(0 if answer['match'] else 1)
