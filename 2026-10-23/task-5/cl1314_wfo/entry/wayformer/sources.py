"""Use only in a separately authorized training or P7 process. No live defaults or command line."""
from pathlib import Path
from types import SimpleNamespace
from hashlib import sha256
from contextlib import contextmanager
from .facts import ORIGINS,ROOTS_SHA
from .binding import PINS,SEEDS,need
from .order_origin import SOURCE
import csv,io,json,os
def digest(data):return sha256(data).hexdigest()
def fixed(data,want):
    need(digest(data)==want)
    return json.loads(data)
def train_list(raw,configs):
    need(digest(raw)==ROOTS_SHA and set(configs)==set(SEEDS))
    roots=list(csv.DictReader(io.StringIO(raw.decode('utf8').lstrip('\ufeff')),delimiter='\t'))
    need(len(roots)==100 and sum(int(r['h_count'])for r in roots)==486484)
    for s,data in configs.items():
        cfg=fixed(data,PINS[s]['config'])['fields']['train_roots']['value']
        need(len(cfg)==len(roots))
        for i,(r,c) in enumerate(zip(roots,cfg)):
            need(int(r['root_index'])==i and int(r['h_count'])==c['h_count'])
            need(all(r[k]==c[k] for k in ('root_id','artifact_sha256','h5_dir')))
    return roots
def training_factory(R,manifest,seed):
    spec=ORIGINS[seed]
    m=fixed(manifest,spec['sha'])
    need(m['seed']==seed)
    src={x['name']:x for x in m['files'] if x['name'].startswith('source/')}
    rows={k:v['sha256'] for k,v in src.items()}
    need(digest(json.dumps(rows,sort_keys=True).encode())==PINS[seed]['source'])
    for k,v in src.items():
        p=Path(spec['source'])/k[len('source/'):]
        need(str(p)==v['source'] and R.sha_file(p)==v['sha256'])
    # P6 model_factory binds source under <files>/source. Reuse its import verification on 142.
    class Local:
        def __truediv__(self,name):
            need(name=='source')
            return Path(spec['source'])
    return R.model_factory(Local(),rows),Path(spec['model'])
@contextmanager
def training_inputs(r,accepted):
    # Caller supplies in-domain accepted P8/P9/P10 evidence and immutable LZF identity.
    # CL268 does not require rehashing the whole H5. No file_list pickle.
    import h5py
    root=Path(r['h5_dir'])
    need(accepted['root_id']==r['root_id'] and accepted['h5']==r['artifact_sha256'])
    need(accepted['multiplicity_checked'] is True and accepted['records']==int(r['h_count']))
    with Path(r['identity_path']).open('rb') as f:
        raw=f.read()
    need(digest(raw)==r['identity_original_sha256'])
    def pair(line):
        x=json.loads(line)
        return x['scenario_id'],x['sdc_id']
    records=[pair(line) for line in raw.splitlines()]
    need(len(records)==int(r['converted']))
    with h5py.File(root/'0.h5','r') as f:
        need(len(f)==int(r['h_count']))
        yield f,records,accepted.get('target_counter')
class Windows:
    def __init__(self,H,root,idx):
        self.H,self.root,self.rows=H,root,idx['windows']
    def __len__(self):return len(self.rows)
    def __getitem__(self,i):return self.H.load_window(self.root,self.rows[i])
def order_sources(H,A,L,seed,cache,cache_sha):
    src=Path(ORIGINS[seed]['F'])
    seal=fixed((src/'SEAL.json').read_bytes(),PINS[seed]['F_seal'])
    need(seal['status']=='sealed' and seal['shards']==5858)
    need(seal['files']['HEADER.json']['sha256']==SOURCE[seed]['header'])
    need(cache_sha==SOURCE[seed]['action_cache_index_sha256'] and str(cache)==SOURCE[seed]['action_cache'])
    ledger=L.Ledger(src/'ledger',seal['files']['ledger/INDEX.json']['sha256'])
    need(ledger.index['header_sha256']==seal['files']['ledger/HEADER.json']['sha256'])
    model=ledger.header['model']
    need(all(model[k+'_sha256']==PINS[seed][k] for k in ('config','source','checkpoint')))
    need(cache_sha==ledger.header['cache_sha256'] and ledger.header['batch_size']==128)
    idx=H.load_cache_index(cache,cache_sha)
    return H,A,ledger,Windows(H,cache,idx)
