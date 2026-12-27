"""Original restricted supervisor only. Pair stages get separate empty directories.
The supervisor retains custody, prior-source verification and approved projections.
No channel, shell, credential, decision or default success."""
import os
import stat
from hashlib import sha256
from .item7 import SEEDS,need
from .receipt import wire

def digest(data):
    return sha256(data).hexdigest()

def fresh(root,name):
    p=root/name
    p.mkdir(mode=0o700,exist_ok=False)
    private(p)
    sync(root)
    return p

def private(p):
    st=p.lstat()
    need(p.is_absolute() and p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode))
    need(st.st_uid==os.geteuid()!=0 and stat.S_IMODE(st.st_mode)==0o700)

def sync(p):
    fd=os.open(p,os.O_DIRECTORY|os.O_NOFOLLOW|os.O_RDONLY)
    try:os.fsync(fd)
    finally:os.close(fd)

def put(p,data):
    need(type(data) is bytes and len(data)>0)
    with os.fdopen(os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600),'wb') as f:
        need(f.write(data)==len(data))
        f.flush()
        os.fsync(f.fileno())
    return digest(data)

def checked(p,pin):
    st=p.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_uid==os.geteuid() and st.st_nlink==1)
    need(stat.S_IMODE(st.st_mode)==0o600 and digest(p.read_bytes())==pin)

class PairStore:
    """Bind as issuer.empty_pair_once(seeds,mm,ids) inside an already admitted job.
    policy is supplied by the signed field contract, never by a worker.
    policy.project checks the complete permitted scalar schema before staging.
    """
    def __init__(self,root,seeds,mm,ids,policy):
        private(root)
        need(len(seeds)==2 and seeds[0]<seeds[1] and set(seeds)<=set(SEEDS))
        need(len(ids)==len(set(ids))==5858)
        self.seeds,self.mm,self.ids,self.policy=seeds,mm,tuple(ids),policy
        need(policy.original_pair(root,seeds,mm,self.ids) is True)
        self.root=fresh(root,'%d_%d'%seeds)
        self.closed={}
        self.start(168)
    def start(self,k):
        self.phase=k
        self.receipts={}
        self.rows=[]
        self.path=fresh(self.root,str(k))
    def match_prior_m(self,mm):
        return self.mm==mm and self.policy.original_threshold(self.seeds,mm) is True
    def project(self,field,data):
        need(type(data) is bytes and self.policy.project(self.seeds,self.phase,field,data) is True)
        return data
    def private_prefix(self,key,data,pin):
        need(self.phase==168 and key in (self.seeds,self.seeds[::-1]) and digest(data)==pin)
        name='prefix_%d_%d.json'%key
        self.receipts[name]=put(self.path/name,self.project(name,data))
        return True
    def scalar_only(self,phase,payload):
        need(phase==self.phase and len(self.rows)<len(self.ids))
        self.rows.append(self.project(('row',len(self.rows),self.ids[len(self.rows)]),payload))
        return True
    def finish_verify_once(self,pins,summary):
        k=self.phase
        need(k in (168,176) and k not in self.closed and self.match_prior_m(self.mm))
        need(len(self.rows)==len(self.ids) and len(self.receipts)==(2 if k==168 else 0))
        framed=b''.join(len(row).to_bytes(8,'big')+row for row in self.rows)
        need(pins==(k,len(self.ids),digest(framed),digest(summary)))
        self.project('table',summary)
        files=self.policy.project_tables(self.seeds,k,self.mm,tuple(self.rows),summary)
        expected={'BANDS.json','RUN_CHECKS.json','WRAPPER_VALUES.json'}
        expected.update(('window_cross.csv','T1_H_consistency.csv','T2_D_within.csv','T3_oracle_transfer.csv',
            'T4_supplement_posthoc.csv') if k==168 else
            ('PER_WINDOW_CL176.csv','T1_effect_agreement.csv','T2_transfer_split.csv','T3_checks.csv'))
        need(type(files) is dict and set(files)==expected)
        need(self.policy.compare_tables(self.seeds,k,pins,files,self.mm) is True)
        for name in sorted(expected):
            self.receipts[name]=put(self.path/name,self.project(name,files[name]))
        self.rows.clear()
        prior=None if k==168 else self.closed[168][3]
        manifest=wire((self.seeds,self.mm,pins,prior,sorted(self.receipts.items())))
        self.receipts['MANIFEST']=put(self.path/'MANIFEST',manifest)
        for name,pin in self.receipts.items():checked(self.path/name,pin)
        need(set(os.listdir(self.path))==set(self.receipts))
        sync(self.path)
        self.receipts['COMPLETE']=put(self.path/'COMPLETE',wire((pins,digest(manifest))))
        sync(self.path)
        self.closed[k]=(pins,self.path,dict(self.receipts),digest(manifest))
        self.phase=None
        return self.check_complete_and_hashes(pins)
    def check_complete_and_hashes(self,pins):
        k=pins[0]
        need(k in self.closed and self.match_prior_m(self.mm))
        for phase in ((168,) if k==168 else (168,176)):
            prior,p,files,_=self.closed[phase]
            private(p)
            need(set(os.listdir(p))==set(files))
            for name,pin in files.items():checked(p/name,pin)
        need(pins==prior)
        return True
    def next_stage(self,pins):
        need(self.phase is None and pins[0]==168 and set(self.closed)=={168})
        need(self.check_complete_and_hashes(pins))
        self.start(176)
        return True
