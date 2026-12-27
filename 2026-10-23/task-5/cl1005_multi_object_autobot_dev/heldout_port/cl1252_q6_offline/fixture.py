"""Only invented identities and mocked output syscalls. Run from this folder with -B."""
import sys, os, subprocess, hmac, hashlib, json
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
from datetime import date
import numpy as np
import q6 as q
from counter import Counter, DB
root=Path(__file__).resolve().parent
sys.path[1:1]=[str(root.parent/'cl1230b_offline'),str(root.parent/'cl1230_interfaces')]
from provider import Provider
import scene,audit

class Toy:
    def __init__(self,label):self.label=label
    def public_bytes_raw(self):return self.label
    def sign(self,data):return hmac.digest(self.label,data,'sha256')
    def verify(self,sig,msg):q.need(hmac.compare_digest(sig,self.sign(msg)))
owner=Toy(b'fixture-only-owner')
issuer=Toy(b'fixture-only-counter')

class Policy:
    def taipei_today_and_acceptance(self):return date(2026,12,15),None
    def attest_isolated_namespace(self,p):return p.leaf.startswith('/invented/')

class Service(Counter):
    def reserve_once(self,msg,sig):
        result=super().reserve_once(msg,sig)
        if self.case=='interrupt' and len(self.sequences)==2:
            # Emulate loss after commit, before a reply reaches the caller.
            os._exit(73)
        return result
    def acknowledge(self,data):
        result=super().acknowledge(data)
        if self.case=='directory' and json.loads(data)['status']=='directory-created':
            os._exit(72)
        return result

class Storage:
    def __init__(self,service): self.service=service
    def mkdir(self,path):
        assert self.service.next=='pending-mkdir'
        with patch('os.mkdir') as op:
            q.Posix().mkdir(path)
            op.assert_called_once_with(path,0o700)
    def exclusive(self,path,data,state):
        assert self.service.next=='pending-exclusive'
        calls=[]
        def create(p,flags,mode):
            assert flags&os.O_EXCL and flags&os.O_WRONLY and mode==0o600 and p==path
            calls.append('open')
            return 54
        def write(fd,b):
            assert fd==54 and b is data and hashlib.sha256(b).hexdigest()==state['write_sha256']
            calls.append('write')
            return len(b)
        def close(fd):
            calls.append('close')
            if self.service.case=='close-fault':raise OSError('simulated close uncertainty')
        with patch('os.open',create),patch('os.write',write),patch('os.close',close),patch('os.fsync',lambda fd:calls.append('sync')),patch('os.O_NOFOLLOW',1<<28,create=True),patch('os.O_CLOEXEC',1<<29,create=True),patch('builtins.open',side_effect=AssertionError):
            q.Posix().exclusive(path,data,state)
        assert calls==['open','write','sync','close']
    def external(self,path,body):
        self.service.external(path,body)

def history():
    meta=dict(window_id='toy',status='cached',slot_ids=['ego']+[None]*14,cand_ids=[],feat_ids=[],
              N_w=0,L_w=0,n_valid=1,n_occ=0,sdc_id='ego',pool_cur_invalid=0,cand_cur_invalid=0)
    arrays=dict(feat_dist_t0_m=np.empty(0),feat_type_code=np.empty(0,int),feat_cur_valid=np.empty(0,bool),
                feat_hist_valid_frames=np.empty(0,int))
    for name,size in [('s0_',15),('cand_',0)]:
        arrays[name+'obj_trajs']=np.zeros((size,21,9))
        arrays[name+'obj_trajs_mask']=np.zeros((size,21),bool)
    arrays['s0_obj_trajs_mask'][0]=True
    yield meta,arrays

def candidate(c,case,mode='standin'):
    identity='invented-'+case
    caller=q.digest(identity.encode())
    ordinary='/invented/ordinary/'+case
    p=q.Plan(caller,q.digest(b'toy-release'),q.digest(b'toy'),'/invented/separate/'+case,
             ordinary+'/WRITE_RECEIPT.json',(ordinary,),scene.PURPOSE)
    tickets=[owner.sign(q.canonical(dict(domain='CL1230-Q6-v1',plan=vars(p),op=op,count=1,target=target,
                                         expiry='2027-06-30'))) for op,target in
             [('mkdir',p.leaf),('exclusive',p.leaf+'/WINDOW_ERRORS_MAIN.npz')]]
    session=q.Session(p,q.PinnedAuthority(owner,issuer,c,Policy()),tickets,Storage(c))
    tokens={k:[b'invented-marker-not-present'] for k in ('window key','recording','vehicle-day','vehicle','H5 group')}
    tokens['date']=[b'1971-02-03']
    provider=Provider(session,history,None,tokens,audit.found)
    run=NS(a=NS(mode=mode,release_sha=p.release),cfg={'write_all_action_errors':False},root=ordinary)
    provider.prepare(run,NS(n=1,keys=['toy'],L=[0]),scene.PURPOSE,caller_run=caller)
    return identity,session,provider

def refuse(fn):
    try:fn()
    except q.Stop:return
    raise AssertionError('expected refusal')

def worker(case):
    c=Service(owner,issuer.sign,create=case=='zero')
    c.case=case
    if case=='zero':
        refuse(lambda:candidate(c,case,'real'))
        print('real mode refused by provider before evaluation')
    identity,s,provider=candidate(c,case)
    c.start(identity,s.plan,s.messages)
    if case=='zero':return
    loss={system:{arm:np.array([1.25]) for arm in scene.ARMS} for system in scene.SYSTEMS}
    def report(e):assert e['ok'] and not c.sequences
    if case=='close-fault':
        refuse(lambda:provider.retain(loss,1,report))
        assert s.phase=='unknown'
        refuse(lambda:provider.retain(loss,1,report))
        return
    r=provider.retain(loss,1,report)
    assert c.next=='done' and s.phase=='done' and not r['readback']
    print('successful order: reserve mkdir, mkdir, durable ack, reserve exclusive, open write sync close, external receipt, durable ack')

def check(names):
    c=Counter(owner,issuer.sign)
    rows=list(c.trace())
    assert len(rows)==len(names)
    seq=0
    for (identity,events,acks),name in zip(rows,names):
        assert identity=='invented-'+name
        n={'zero':0,'directory':1}.get(name,2)
        assert events==[(seq+i+1,op) for i,op in enumerate(['mkdir','exclusive'][:n])]
        seq+=n
        expected=['directory-created'] if n else []
        if name=='success':expected.append('written')
        if name=='close-fault':expected.append('unknown-stop')
        assert list(acks)==expected
        _,s,_=candidate(c,name)
        refuse(lambda:c.reserve_once(s.messages[1],s.signatures[1]))
        refuse(lambda:c.start(identity,s.plan,s.messages))
        assert list(c.trace())==rows
        print(name,'evaluations=1','Q6='+str(n),events,'acks',expected,'restart blocked replay and continuation')
        if name in ('success','close-fault'):
            r=acks[expected[-1]]
            assert r['write_complete'] and r['file_sync'] and r['bytes_supplied']==r['written']>0
            assert r['close_complete']==(name=='success') and r['readback'] is False
            print({k:r[k] for k in ('write_sha256','bytes_supplied','written','write_complete','file_sync','close_complete','readback','directory_sync')})
            row=c.db.execute('SELECT body FROM receipts WHERE run=?',(s.plan.run,)).fetchone()
            if name=='success':assert q.digest(row[0])==r['receipt_sha256']
            else:assert row is None
    print('monotonic last sequence',seq)

if __name__=='__main__':
    if len(sys.argv)>1:
        if sys.argv[1]=='trace':check(sys.argv[2:])
        else:worker(sys.argv[1])
    else:
        assert not DB.exists()
        names=[]
        for case,code in [('zero',0),('directory',72),('interrupt',73),('close-fault',0),('success',0)]:
            cmd=[sys.executable,'-B','-X','utf8',str(Path(__file__).resolve())]
            r=subprocess.run(cmd+[case])
            if r.returncode!=code:raise RuntimeError((case,r.returncode))
            names.append(case)
            subprocess.run(cmd+['trace',*names],check=True)
        print('PASS independent synthetic evaluations; no replay, no retained output or readback')
