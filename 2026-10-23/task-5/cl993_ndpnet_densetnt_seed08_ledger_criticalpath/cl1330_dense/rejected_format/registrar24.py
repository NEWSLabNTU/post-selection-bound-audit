"""Dormant in-process 241 T1 receiver. No authorizer, CLI, default source or retry.
The original trusted parent authenticates the later grant, K6 disposition,
private release, bridge registry and the code tree BEFORE loading this unit.
"""
import hashlib
import json
import os
import socket
import stat
import sys
import time
from contextlib import contextmanager
from pathlib import Path

SEEDS=(20261006,20261007,20261008)
PINS={
 'entry24':'ba0437626c6d6b52d7be6303a53a12ac9f4a7ad1b07953f75fb5b45c7dff089b',
 't1_receiver24':'568a65e62f73173024f55c4e686633624af1eff03d63cb34fc6c8d9c067fcc97',
 'paper23':'7494b89d6367200de35b0c48620ae596f7eacdc001d3b33dddb8dbf66ff3df78',
 'paper_routes23':'69aa79a3c1a34a0d64b944d6147c48939dd30968f35cb423d8ba78cfadbffbec',
 't1_receiver29':'4c64a8b16f2793af9dbf48840b85fbb2142c95d9ad32ef77f4928e4a8531ef6f',\n 'paper29':'743418030a7118b3b44f916201a531bca2f808f39456aea5ae4ef37e7c400bba',\n 'tables29':'90c58528991b51d9b8f7d821ce297c0d9af9aa1718035abbd157a677e7bf0827',\n 'executed29':'c7856e4c379aa5dc64baa1cc48ebfcd9a9d68704820507e5eaf7c33fd6840278',\n 'paper24':'b9b5eb2f87fa240f72e5b548955609fa4f87d93f55dd064d3b5fb947ec8f3169'}
REF='4e9f6b40aadf9dcd3c115b975b289f64f4d1136d9b6e62786b22bd967fc781bb'
E9_OWNER='cef56dcfca4b2cdb87f7f48fe9f0e114656d6c158dec2c9d07009462ed62125c'

def need(ok):
    if not ok:raise RuntimeError('T1 HOLD; preserve original attempt')

def sha(b):
    return hashlib.sha256(b).hexdigest()

def wire(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,allow_nan=False).encode()

def ident(x):
    return sha(wire(x))

def code(mod):
    p=Path(mod.__file__)
    need(p.resolve(strict=True)==p and p.is_file())
    return sha(p.read_bytes())

def directory(fd):
    a=os.fstat(fd)
    need(stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid() and stat.S_IMODE(a.st_mode)==0o700)
    return [a.st_dev,a.st_ino]

class Registrar:
    scope='T1'
    def __init__(self,grant,grant_pin,plans,cfg,main,source,fd,out,*,handoff_before_truth):
        need(callable(handoff_before_truth))
        self.handoff_before_truth=handoff_before_truth
        self.pid=os.getpid()
        self.g,self.tag,self.plans=grant,grant_pin,plans
        self.cfg,self.pin,self.main=cfg,main,ident(cfg),main
        self.source,self.fd,self.out=source,fd,out
        self.reserve_original=source.reserve
        self.phase='initial'
        self.active=None
        self.done=[]
        self.chain=grant_pin
        self.check()
        need(not os.listdir(fd) and not os.path.lexists(out))
        need(out.is_absolute() and out.parent.resolve(strict=True)==out.parent)
        need(str(out)==grant['output'] and out.name not in ('','.','..'))
        st=out.parent.stat()
        need(stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o700)
        need([st.st_dev,st.st_ino]==grant['output_parent']!=grant['journal'])
        need(set(grant['sources'])==set(map(str,SEEDS)))
        need(all(len(bytes.fromhex(h))==32 and int(h,16)>0 for h in grant['sources'].values()))
        need(callable(source.reserve) and source.scope=='T1' and code(type_module(source))==grant['provider_code'])

    def check(self):
        g=self.g
        need(os.getpid()==self.pid and ident(g)==self.tag and directory(self.fd)==g['journal'])
        need(g['scope']=='T1' and g['model']=='DenseTNT' and g['seeds']==list(SEEDS))
        need(g['not_before_ns']<=time.time_ns()<g['expires_ns'])
        need(g['plans']==list(map(ident,self.plans)) and g['configuration']==self.pin==ident(self.cfg))
        need(g['attempt']==self.plans[2]['attempt'] and g['attempt'])

    def commit(self,name,body):
        # Exclusive durable record. A record is committed only with its .done directory.
        # Neither an interrupted write nor a failed callback can be reclaimed.
        self.check()
        self.phase='locked'
        data=wire(dict(attempt=self.g['attempt'],grant=self.tag,config=self.pin,
                       previous=self.chain,stage=name,body=body))
        flags=os.O_EXCL|os.O_CREAT|os.O_NOFOLLOW|os.O_RDWR|os.O_CLOEXEC
        f=os.open(name,flags,0o600,dir_fd=self.fd)
        try:
            need(os.write(f,data)==len(data))
            os.fsync(f)
            st=os.fstat(f)
            need(st.st_nlink==1 and stat.S_IMODE(st.st_mode)==0o600)
            need(os.pread(f,len(data)+1,0)==data)
        finally:os.close(f)
        os.fsync(self.fd)
        self.check()
        os.mkdir(name+'.done',0o700,dir_fd=self.fd)
        os.fsync(self.fd)
        self.chain=sha(data)
        self.phase=name

    def verify_later_t1(self,approval,reading):
        self.check()
        need(self.phase=='initial' and reading is self.plans[2] and self.g['approval']==ident(approval))
        need(approval['ruling']!=E9_OWNER and approval['ruling']==self.g['ruling']==self.cfg['clearance'])
        need(approval['accepted_K6']==self.g['accepted_K6']==self.cfg['positive_control'])
        need(approval['T1_private']==self.g['T1_private'])
        need(self.cfg['source']==reading['activation'] and self.cfg['train_sha']==REF)
        need(self.cfg['scope']=='T1' and self.cfg['model']=='DenseTNT')
        self.phase='verified'
        return True

    def released(self,p,c):
        self.check()
        return self.phase=='begin' and self.pin==p and c is self.cfg

    def verify(self,p,c):
        need(self.released(p,c))
        self.commit('reader',self.g['plans'])
        return True

    @contextmanager
    def reserve(self,p,s,scope):
        i=len(self.done)
        need(p==self.pin and scope=='T1' and i<3 and s==SEEDS[i] and self.active is None)
        need(self.phase==('reader' if not i else 'closed-'+str(SEEDS[i-1])))
        if i==0:
            # All three bound_table calls have returned. The original supervisor
            # authenticates this event's three ACKs, actual EOF and PC handoff.
            # Consume before calling. No retry, no intervening journal record.
            self.phase='locked'
            confirm=self.handoff_before_truth
            self.handoff_before_truth=None
            self.check()
            need(confirm() is True)
            del confirm
        h=self.g['sources'][str(s)]
        self.commit('reserve-'+str(s),h)
        self.active=s
        seen=set()
        folds=[]
        owner=self
        class Stream:
            def read(self,seed,w):
                need(seed==owner.active==s and owner.phase=='reserve-'+str(s))
                need(time.time_ns()<owner.g['expires_ns'] and os.getpid()==owner.pid)
                need(w not in seen and len(seen)<5858)
                seen.add(w)
                folds.append([w,owner.main.common.fold_of(w)])
                return provider.read(s,w)
        self.folds=folds
        # Only the original authorized source receives this capability.
        with self.reserve_original(p,s,scope) as provider:
            need(provider.source_sha256==h and callable(provider.read))
            yield Stream()
        need(self.phase=='accepted-'+str(s) and self.active==s)
        self.commit('closed-'+str(s),self.seed_pin)
        self.done.append(s)
        self.active=self.folds=None

    def accept(self,s,h):
        need(self.active==s and self.phase=='reserve-'+str(s))
        need(len(self.folds)==5858 and ident(self.folds)==self.cfg['folds'])
        need(type(h) is str and len(bytes.fromhex(h))==32 and int(h,16)>0)
        # main.accepted owns the actual private readback, not this registrar.
        self.commit('accepted-'+str(s),h)
        self.seed_pin=h

    def receive_primary_once(self,pin,passing,rows):
        need(self.phase=='closed-'+str(SEEDS[-1]) and tuple(self.done)==SEEDS and pin==self.pin)
        need(self.active is None and tuple(s for s in SEEDS if s in passing)==passing)
        self.commit('primary',dict(passing=passing,rows=rows))
        self.primary=self.chain
        return True

    def receive_supplement_once(self,pin,text):
        need(self.phase=='primary' and pin==self.pin and type(text) is str and text)
        self.commit('supplement',dict(primary=self.primary,tsv=text))
        self.supplement=self.chain
        return True

def type_module(obj):
    return sys.modules[type(obj).__module__]

def run241(*,grant,authenticated_pin,approval,k6_acceptance,private_release,
           layout,root,main,paper,same,parent,tables,gain,entry,receiver,
           bridge_registry,plans,observed,offers,leg_fds,cfg,source,fd,out,handoff_before_truth):
    """Only the original authenticated 241 parent supplies these arguments.
    authenticated_pin is obtained independently of the submitted plans.
    k6_acceptance and private_release are existing adjudicated receipt bytes.
    The parent must never feed an E9 run receipt in lieu of adjudication.
    """
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    need(ident(grant)==authenticated_pin and grant['registrar']==code(sys.modules[__name__]))
    need(grant['layout']==entry.LAYOUT==sha(layout) and grant['callbacks']==PINS)
    import t1_receiver29,paper29,tables29,executed29
    need(t1_receiver29.base is receiver and t1_receiver29.paper29 is paper29 and paper29.paper24 is receiver.paper24)
    need(tables29.base is tables and tables29.e is executed29)
    mods=(entry,receiver,receiver.paper23,receiver.paper_routes23,t1_receiver29,paper29,tables29,executed29,receiver.paper24)
    for name,mod in zip(PINS,mods,strict=True):
        need(sys.modules[name] is mod and code(mod)==PINS[name])
    need(grant['bridge_registry']==code(type_module(bridge_registry)))
    need(tuple(main.SEEDS)==SEEDS and grant['observed']==ident(observed))
    need(type(k6_acceptance) is bytes and type(private_release) is bytes)
    need(k6_acceptance and private_release and k6_acceptance!=private_release)
    need(sha(k6_acceptance)==grant['accepted_K6'] and sha(private_release)==grant['T1_private'])
    need(grant['K6_decision']=='accepted' and grant['K6_groups']==107)
    need(grant['private_scope']=='T1' and grant['ruling']!=E9_OWNER)
    need(all(receiver.receipt(grant[k]) for k in ('ruling','accepted_K6','T1_private')))
    src,dst,reading=plans
    need(src['reader_scope']==dst['reader_scope']==reading['scope']=='T1')
    need(src['configuration']==dst['configuration']==reading['configuration']==ident(cfg))
    need(src['refs']==dst['refs']==REF and reading['table_plan']==ident(dst))
    need(cfg['code']==main.code() and cfg['model']=='DenseTNT' and cfg['scope']=='T1')
    need(set(cfg['ledgers'])==set(map(str,SEEDS)) and observed['host']=='241')
    consume=entry.bind241(layout,root,main,paper,same,parent,tables,gain)
    runtime=Registrar(grant,authenticated_pin,plans,cfg,main,source,fd,out,
                      handoff_before_truth=handoff_before_truth)
    recipient=t1_receiver29.receiver(reading,approval,runtime)
    need(runtime.phase=='verified')
    runtime.commit('begin',dict(approval=grant['approval'],reader=ident(reading)))
    close=consume(bridge_registry,src,dst,reading,observed,offers,leg_fds,
                  cfg,runtime,out,recipient)
    need(runtime.phase=='supplement' and receiver.receipt(close))
    need(close==ident(dict(plan=ident(dst),seeds=list(SEEDS))))
    runtime.commit('complete',dict(bridge=close,primary=runtime.primary,supplement=runtime.supplement))
    return runtime.chain
