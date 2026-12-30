"""28G foregound worker, no CLI or external paths from input records."""
import os,sys,io,csv,stat,json,hashlib,ast,math,zipfile,struct,time
import encodings.utf_8_sig,encodings.latin_1
import numpy as np
import table2 as t
import extensions as e
import cells_g as cells
import old_g as old
import additions_g as more
from table2 import need,SEEDS,MODELS

ROOT='/home/thsxw/cl1329_b2_01/item28g01'
SOURCE='/home/thsxw/cl1329_deep_1225/deep_02.py'
SOURCE_SHA='72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2'
NDP_ROOT = '/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01'

AB_ROOT = '/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root/seed'

WF_ROOT = '/home/thsxw/WF-MAIN-CL1313-a01'

K31 = '/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl'
K31_SHA = '74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855'

def ab_files(root, seed):
    d = os.path.join(root, seed)
    return [os.path.join(d, x) for x in ('ARM_GAINS.csv', 'window_quantities.csv', 'SEED_AGGREGATES.json',
                                         'store_%s.npz' % seed)]

def wf_path(root, seed):
    return os.path.join(root, 'WF-MAIN-CL1313-%s-a01' % seed[-2:], 'private', 'REDUCED.bin')


def names():
    paths={'decoder_spec':SOURCE,'history':K31}
    for s in SEEDS:
        for k,name in zip(('ab-arm','ab-q','ab-meta','ab-store'),ab_files(AB_ROOT,s)):
            paths[s+k]=name
        paths[s+'ab-id']='/mnt/evo/thsxw/womd_eval/formal_v1/'+('phase_b_s3' if s==SEEDS[-1] else 'phase_b_r3')+'/ledger_'+s+'/ACTION_IDENTITIES.jsonl'
        for k,file in [('nd-actions','actions.jsonl'),('nd-meta','seed.json')]:
            paths[s+k]=NDP_ROOT+'/restricted/'+s+'/'+file
        paths[s+'wf']=wf_path(WF_ROOT,s)
    return paths

def digest(buf):
    return hashlib.sha256(buf).hexdigest()

def memo(buf):
    # Read only the three identity-file pins and directory constants from the bound code.
    need(digest(buf)==SOURCE_SHA,'source')
    tree=ast.parse(buf)
    item,=[n for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and
           isinstance(n.targets[0],ast.Name) and n.targets[0].id=='AUTOBOT']
    out={}
    for key,val in zip(item.value.keys,item.value.values):
        seed=ast.literal_eval(key)
        row={k.arg:ast.literal_eval(k.value) for k in val.keywords if k.arg in ('dir','identities')}
        need(row['dir']+'/ACTION_IDENTITIES.jsonl'==names()[seed+'ab-id'],'identity-path')
        out[seed]=row['identities']
    need(tuple(out)==SEEDS and len(set(out.values()))==1,'identity-version')
    return out

def read_cells(get,pins):
    b=cells.Bundle()
    for s in SEEDS:
        meta=json.loads(get(s+'nd-meta'),object_pairs_hook=cells.unique)
        b.add('NDPNet',s,meta,cells.nd(meta,get(s+'nd-actions')))
    ident=None
    for s in SEEDS:
        buf=get(s+'ab-id')
        need(digest(buf)==pins[s],'ab-version')
        if ident is None:ident=cells.identities(buf)
        del buf
    for s in SEEDS:
        meta=json.loads(get(s+'ab-meta'),object_pairs_hook=cells.unique)
        b.add('AutoBot',s,meta,cells.ab(meta,get(s+'ab-arm'),get(s+'ab-q'),get(s+'ab-store'),ident))
    del ident
    b.wf_draws=[]
    for s in SEEDS:
        z=cells.reduced_load(get(s+'wf'))
        need(type(z) in (list,tuple) and len(z)==12,'reduced')
        need(type(z[0]) is int and z[0]==int(s),'wf-seed')
        if not cells.raw_gate(z[3]):
            raise t.Stop('wf-unpassed-no-rows' if z[9] is None else 'wf-unpassed-with-rows')
        need(z[9] is not None and z[10] is not None and z[11] is not None,'wf-passed-missing')
        draw=z[1]
        need(type(draw) in (tuple,list) and len(draw)==4,'wf-draw-fields')
        b.wf_draws.append((draw[2],draw[3]))
        b.add('Wayformer',s,z[3],cells.wf(z))
        del z
    return b

def first(b,M,seal,synthetic=False):
    ref,batches,pools,arms=b.finish()
    if not synthetic:need(len(ref.ids)==5858,'registered-axis')
    pin=old.matrix_digest(M)
    need(pin==t.draw_pin(M),'matrix')
    prefix=t.draw_pin(M[:2 if synthetic else old.PREFIX_ROWS])
    need(len(b.wf_draws)==len(SEEDS) and all(pair==(pin,prefix) for pair in b.wf_draws),'wf-draw')
    state=t._prepare(ref,batches,M,pin,synthetic)
    rows,historic=old.fields(ref,batches,b.aux,M)
    old.verify(rows,seal)
    packet=t.exact_payload(t._panel(M,state,state[0]))
    return packet,(ref,state,pools,arms),bool(np.array_equal(historic,state[0]))

def same_pool(pools,ids):
    by={m:e.index(pools[m],ids,e.Pool) for m in MODELS}
    for i in range(len(ids)):
        group=[by[m][i] for m in MODELS]
        if group[0].ego=='unconfirmed-ab-roster':return False
        if not all(x.ego==group[0].ego and set(x.pre)==set(group[0].pre) for x in group[1:]):return False
    return True

def flow(store,pins,seal,M=None):
    store.stage('menues')
    b=read_cells(store.get,pins)
    store.stage('legacy')
    synthetic=M is not None
    if not synthetic:M=old.build_matrix(len(b.ids))
    payload,(ref,state,pools,arms),same=first(b,M,seal,synthetic)
    store.save('overall',payload)
    store.stage('overall-readback',{'same_masks':same,'gates':ref.gates})
    if not same_pool(pools,ref.ids):
        store.save('additional',t.exact_payload({'missing':'common-pool'}))
        return 'POOL_GAP'
    store.stage('secondary')
    data=store.get('history')
    if not synthetic:need(digest(data)==K31_SHA,'history-identity')
    anchors,proof=more.history(data,ref)
    del data
    store.save('additional',more.extra(ref,M,state,pools,arms,b.baselines,anchors,proof))
    return 'BOTH'

class Store:
    def __init__(self):
        self.allowed=names()
        self.reads={}
        self.saves={}
        self.current='begin'
        self.active=None
        self.audit=ROOT+'/audit.jsonl'
        self.folder=os.open(ROOT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW)
        self.out=os.open(self.audit,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        self.lib=tuple(os.path.abspath(d)+'/lib/python%d.%d/'%sys.version_info[:2] for d in (sys.prefix,sys.base_prefix))
    def guard(self,event,args):
        if event in ('subprocess.Popen','os.system','os.rename','os.remove','os.rmdir','os.link','os.symlink','socket.connect'):
            raise PermissionError('operation')
        if event!='open' or isinstance(args[0],int):return
        p=os.path.abspath(os.fsdecode(args[0]))
        write=bool(args[2]&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND))
        if self.active==(p,write) or (not write and p.startswith(self.lib)):return
        raise PermissionError('file')
    def stage(self,name,meta=None):
        self.current=name
        buf=t.exact_payload(dict(stage=name,meta=meta,time=time.time()))+b'\n'
        need(os.write(self.out,buf)==len(buf),'journal')
        os.fsync(self.out)
    def access(self,path,flags):
        self.active=(path,bool(flags&os.O_WRONLY))
        try:return os.open(path,flags|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
        finally:self.active=None
    def get(self,key):
        need(key in self.allowed and key not in self.reads,'whitelist')
        p=self.allowed[key]
        need(os.path.realpath(p)==p,'canonical-path')
        self.stage('opening',key)
        fd=self.access(p,os.O_RDONLY|os.O_NONBLOCK)
        with os.fdopen(fd,'rb') as stream:
            a=os.fstat(fd)
            need(stat.S_ISREG(a.st_mode),'type')
            b=stream.read()
            z=os.fstat(fd)
            after=os.stat(p,follow_symlinks=False)
            marker=lambda s:(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
            need(marker(a)==marker(z)==marker(after) and len(b)==a.st_size,'unstable')
        self.reads[key]=[len(b),digest(b),marker(a)]
        self.stage('checked-buffer',[key,self.reads[key]])
        return b
    def save(self,key,b):
        need(key in ('overall','additional','receipt') and key not in self.saves,'output-name')
        p=ROOT+'/'+key+'.json'
        self.stage('saving',key)
        fd=self.access(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL)
        with os.fdopen(fd,'wb') as f:
            need(f.write(b)==len(b),'short')
            f.flush()
            os.fsync(fd)
        os.fsync(self.folder)
        fd=self.access(p,os.O_RDONLY)
        with os.fdopen(fd,'rb') as f:
            a=os.fstat(fd)
            need(a.st_nlink==1 and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o600 and f.read()==b,'readback')
        self.saves[key]=[len(b),digest(b)]
        self.stage('readback',[key,self.saves[key]])
    def close(self):
        os.fsync(self.out)
        os.fsync(self.folder)
        os.close(self.out)
        os.close(self.folder)

def execute(seal,code_hashes):
    store=Store()
    sys.addaudithook(store.guard)
    try:
        store.stage('versions',[code_hashes,sys.version,np.__version__])
        pins=memo(store.get('decoder_spec'))
        status=flow(store,pins,seal)
        expected=set(names())-({'history'} if status=='POOL_GAP' else set())
        need(set(store.reads)==expected and set(store.saves)=={'overall','additional'},'closure')
        store.save('receipt',t.exact_payload(dict(status=status,code=code_hashes,inputs=store.reads,
                                                 outputs=dict(store.saves),old=seal)))
        store.stage('closed',status)
        return status
    except BaseException as exc:
        store.stage('stop',[store.current,type(exc).__name__,str(exc) if isinstance(exc,t.Stop) else None])
        raise
    finally:store.close()
