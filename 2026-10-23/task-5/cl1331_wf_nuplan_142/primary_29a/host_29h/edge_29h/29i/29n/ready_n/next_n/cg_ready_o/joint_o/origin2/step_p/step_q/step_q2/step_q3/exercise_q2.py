"""Local software and handover tests only. Never execute the packaged command."""
import ast
import base64
import csv
import hashlib
import io
import json
import os
from pathlib import Path, PureWindowsPath
import stat
import sys
import types
from types import SimpleNamespace as NS
import zlib

os.environ['OPENBLAS_NUM_THREADS']=os.environ['OMP_NUM_THREADS']='1'
here=Path(__file__).resolve().parent
records=here/'records'


def h(data):
    return hashlib.sha256(data).hexdigest()


def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:
        raise AssertionError(k)


def wire(o):
    return (json.dumps(o,ensure_ascii=True,sort_keys=True,separators=(',',':'))+'\n').encode()


def textpin(s):
    return h(s.encode('ascii'))


def one(path,pin):
    data=path.read_bytes()
    check(path.name,h(data),pin)
    return data


def compile_module(name,source):
    m=types.ModuleType(name)
    m.__file__='fiction:'+name+'.py'
    exec(compile(source,m.__file__,'exec',dont_inherit=True),m.__dict__)
    return m


class Media:
    """No paths on a host. Memory-only openat/write/readback POSIX boundary."""
    O_WRONLY,O_CREAT,O_EXCL,O_NOFOLLOW,O_CLOEXEC = (
        os.O_WRONLY,os.O_CREAT,os.O_EXCL,os.O_NOFOLLOW,os.O_CLOEXEC)
    O_RDONLY,O_NONBLOCK=os.O_RDONLY,os.O_NONBLOCK
    def __init__(self,m,fault=''):
        self.m,self.fault=m,fault
        self.data={}
        self.fds={}
        self.i=100
        self.syncs=[]
    def open(self,name,flags,mode=None,*,dir_fd):
        assert dir_fd==9 and name in self.m.SOFTWARE+(self.m.INDEX,)
        if mode is not None:
            assert flags==(os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC)
            assert mode==0o600
            if name in self.data:
                raise FileExistsError(name)
            self.data[name]=b''
        else:
            assert flags==(os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK|os.O_CLOEXEC)
            assert name in self.data
        self.i+=1
        self.fds[self.i]=name
        return self.i
    def write(self,fd,v):
        name=self.fds[fd]
        if self.fault=='M05' and name==self.m.SOFTWARE[1]:
            return 0
        size=min(877,len(v))
        self.data[name]+=bytes(v[:size])
        return size
    def fsync(self,fd):
        self.syncs.append(fd)
    def stat(self,name,*,dir_fd,follow_symlinks):
        assert dir_fd==9 and not follow_symlinks
        return NS(st_mode=stat.S_IFREG|0o600,st_uid=self.m.OWNER,
                  st_dev=self.m.BASE[0],st_ino=1+list(self.data).index(name),st_size=len(self.data[name]),
                  st_mtime_ns=2,st_ctime_ns=3,st_nlink=2 if self.fault=='M07' and
                  name==self.m.SOFTWARE[0] else 1)
    def fstat(self,fd):
        return self.stat(self.fds[fd],dir_fd=9,follow_symlinks=False)
    def listdir(self,fd):
        assert fd==9
        return list(self.data)+(['shadow.py'] if self.fault=='M03' else [])
    def close(self,fd):
        del self.fds[fd]
    def fdopen(self,fd,mode):
        assert mode=='rb'
        name=self.fds[fd]
        data=self.data[name]
        if self.fault=='M06' and name==self.m.SOFTWARE[0]:
            data=bytes([data[0]^1])+data[1:]
        outer=self
        class File(io.BytesIO):
            def close(self):
                if not self.closed:
                    outer.close(fd)
                super().close()
        return File(data)


def reject(name,func):
    wanted=plan[name]['refusal']
    try:
        func()
    except FileExistsError:
        observed='FileExistsError'
    except (RuntimeError,ValueError) as err:
        observed=str(err)
    else:
        observed='ACCEPT'
    check(name,observed,wanted)
    negative.append(name)


def software():
    global boot_code
    # Decode the inert ASCII constants, not the shell program or its Python body.
    lines=shell.decode('ascii').splitlines()
    check('header',lines[:3],['#!/bin/bash','set -eu',
          'nvidia-smi --query-gpu=index --format=csv,noheader,nounits >/dev/null'])
    check('interpreter',lines[3],
          "exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IBS -X utf8 - <<'CG_SOFTWARE_Q2'")
    check('end',lines[-1],'CG_SOFTWARE_Q2')
    script=ast.parse('\n'.join(lines[4:-1]))
    defs={n.targets[0].id:ast.literal_eval(n.value) for n in script.body if isinstance(n,ast.Assign)}
    check('command constants',sorted(defs),['BOOT','CODE','EXPECTED','PAYLOAD'])
    check('embedded manifest',defs['EXPECTED'],mpin)
    boot_code=base64.b64decode(defs['CODE'],validate=True)
    check('embedded bootstrap',h(boot_code),defs['BOOT'])
    check('same bootstrap',boot_code==(here/'host_q2.py').read_bytes(),True)
    envelope=json.loads(zlib.decompress(base64.b64decode(defs['PAYLOAD'],validate=True)))
    check('embedded index',base64.b64decode(envelope['manifest'])==index,True)
    files={k:base64.b64decode(v,validate=True) for k,v in envelope['files'].items()}
    pins={c:(p,d) for c,p,d in inputs['evidence']}
    expected={name:pins[i][1] for i,name in inputs['modules']}
    expected.update({'live_q2.py':h((here/'live_q2_r2.py').read_bytes()),'host_q2.py':defs['BOOT']})
    check('only software',sorted(files),sorted(expected))
    for name in expected:
        check('embedded '+name,h(files[name]),expected[name])
    check('independent inventory',json.loads(index)['modules'],
          [[key,len(files[key]),expected[key]] for key in ['host_q2.py']+
           [name for _,name in inputs['modules']]+['live_q2.py']])
    m=compile_module('host_q2',boot_code)
    check('live decode',m._decode(defs['PAYLOAD'],mpin)==(index,files),True)
    expected_root='/home/thsxw/wf_cg_dev_29o_a01/software'
    check('POSIX root',json.loads(index)['root'],expected_root)
    nonposix=wire(dict(json.loads(index),root=str(PureWindowsPath(expected_root))))
    reject('M11',lambda:m._validate(nonposix,files,h(nonposix)))
    def put(rack):
        m.os=rack
        try:
            m._write(9,index,files,mpin)
        finally:
            m.os=os
    good=Media(m)
    put(good)
    check('software only writes',(len(good.data),len(good.syncs),len(good.fds)),(21,22,0))
    check('write equality',good.data=={**files,m.INDEX:index},True)
    check('holder directory',m._directory(NS(st_mode=stat.S_IFDIR|0o700,st_uid=m.OWNER,
         st_dev=m.BASE[0],st_ino=22)),(m.BASE[0],22))
    bad=dict(files)
    bad['live_q2.py']=b'!'+bad['live_q2.py'][1:]
    reject('M01',lambda:m._validate(index,bad,mpin))
    reject('M02',lambda:m._validate(index,{k:v for k,v in files.items() if k!='holder_o.py'},mpin))
    reject('M03',lambda:put(Media(m,'M03')))
    reject('M04',lambda:put(good))
    short=Media(m,'M05')
    reject('M05',lambda:put(short))
    check('failed prefix preserved',list(short.data),list(m.SOFTWARE[:2]))
    check('failed first byte set preserved',short.data[m.SOFTWARE[0]]==files[m.SOFTWARE[0]],True)
    reject('M06',lambda:put(Media(m,'M06')))
    reject('M07',lambda:put(Media(m,'M07')))
    reject('M08',lambda:m._directory(NS(st_mode=stat.S_IFDIR|0o755,st_uid=m.OWNER,
                                              st_dev=m.BASE[0],st_ino=22)))
    sys.modules['origin_ready']=types.ModuleType('fiction')
    reject('M09',lambda:m._link(index,files,mpin))
    del sys.modules['origin_ready']
    reject('M10',lambda:m._validate(index,files,textpin('different manifest')))
    graph=m._link(index,files,mpin)
    check('single ordinary module graph',len(graph),19)
    check('selected CL812 worker',graph['live_q2'].junction_o.worker is graph['junction_o'].worker,True)
    check('selected decoder',graph['live_q2'].native_dev_q.Development is graph['native_dev_q'].Development,True)
    return graph,files['live_q2.py']


def delivery(graph,live_src):
    # No service, real reader, split unlock, authority, transport or message invocation here.
    child=graph['live_q2']
    # Separate synthetic namespace for the existing remote role. No peer/IPC tests.
    desk=compile_module('simulated_holder',live_src)
    ref=graph['origin_ready']
    S=graph['cg_supervisor_o']
    engine=graph['cg_single']
    holder=graph['holder_o']
    seed=ref.SEEDS[0]
    entry=textpin('fixture entry')
    runtime=textpin('fixture runtime')
    desk._install('holder',mpin,runtime)
    child._install('child',mpin,runtime)
    fake=records/'fabricated_byte_stream.bin'
    other=records/'unrelated_byte_stream.bin'
    body=b'test data for an ordinary stream, never HDF5\n'
    for p in (fake,other):
        with p.open('xb') as f:
            f.write(body)
    st=fake.stat()
    generation=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
    group=b'{}\n'
    common={k:textpin(k) for k in engine.COMMON}
    common.update(program=ref.ENGINE,registration=ref.PLAN,scope=ref.ORDER,
                  runtime=runtime,group_map=h(group),dev_store=h(body))
    system={k:textpin(k) for k in engine.PER_SEED}
    src=dict(shared=dict(common={k:common[k] for k in
             ('dev_store','group_map','features','folds','cache_index','eval_list')}),
             system={k:system[k] for k in ('checkpoint','ledger_index','ledger_header')},
             historical_index=textpin('historical fiction'))
    proof=dict(generation=textpin('snapshot'),basis=ref.basis(seed,src),
               receipt=textpin('one derived projection'),keys=textpin('roster commitment'),
               pins=dict(columns=common['columns'],roster=common['roster'],projection=system['projection']))
    b=dict(arm=ref.ARM,seed=seed,profile='BOUND_DEV',windows=2915,days=40,common=common,system=system)
    raw=wire(b)
    tickets=tuple(S.Ticket(s,'fiction-'+str(s),h(raw) if s==seed else textpin(str(s))) for s in ref.SEEDS)
    spec=S.Plan(batch='fiction',profile='BOUND_DEV',runtime=runtime,tickets=tickets,
                admin=S.Root(holder.ADMIN,1,2),private=S.Root(holder.PRIVATE,1,3))
    address=dict(batch='fiction',seed=seed,pid=os.getpid(),issue=tickets[0].issue,
                 plan_sha256=h(graph['transfer_o'].plan_bytes(spec)),binding_sha256=h(raw))
    addr=wire(address)
    request=wire(dict(address=address,entry=entry,software=mpin,runtime=runtime,
        owner=ref.DECISION,order=ref.ORDER,registration=ref.PLAN,program=ref.ENGINE,
        arm=ref.ARM,profile='BOUND_DEV',generation=proof['generation'],commitment=h(wire(proof)),
        basis=proof['basis'],keys=proof['keys'],dev_store=h(body),group_map=h(group),
        fields=holder.FIELDS,authorization=system['authorization'],reservation=system['reservation']))
    scope=dict(seed=seed,binding_sha256=h(raw),generation=proof['generation'])
    fixture_gate=dict(split='dev',purpose='scoring',unlocked=True,registration_sha256=ref.PLAN)
    event=textpin('fictional event')
    def endpoint(a,e):
        assert (a,e)==(addr,entry)
        return ('no receiver','no attestor')
    class Rig:
        def __init__(self,case):
            self.case=case
            self.reads=self.maps=self.claims=0
            self.streams=[]
            self.witness=NS(reserved=self.reserved, delivered=self.delivered, paired=self.paired)
            self.un=wire(dict(seed=seed+int(case=='H04'),draft=case=='H05',
                        registration_sha256=textpin('bad') if case=='H06' else ref.PLAN))
            if case=='H26':
                self.un=b'{"draft":false,'+self.un[1:]
            self.grant=request if case!='H02' else wire(dict(json.loads(request),
                                                      address=dict(address,batch='different')))
            receipt=dict(request=h(request),event=event,store=list(generation),current=True,
                         exclusive=True,retained=True,prior_closed=True,single_use=True)
            if case in ('H08','H09','H10','H11','H12'):
                receipt[('current','exclusive','retained','prior_closed','single_use')[int(case[1:])-8]]=False
            if case=='H13':
                receipt['request']=textpin('different')
            if case=='H16':
                receipt['store'][1]+=1
            self.receipt=wire(receipt)
            self.other=wire(dict(receipt,event=textpin('another'))) if case=='H14' else wire(receipt)
            self.desk=desk.HolderDesk(control=self,store=self)
            self.proxy=NS(admit=self.desk.admit,acquire=self.transfer,groups=self.desk.groups)
        def granted(self,a,e):
            assert a==addr and e==entry
            return self.grant,(textpin('bad') if self.case=='H03' else h(self.un))
        def unlock(self,e):
            assert e==entry
            return self.un
        def split(self,split,purpose,data):
            assert (split,purpose)==('dev','scoring') and data==json.loads(self.un)
            return dict(fixture_gate,unlocked=self.case!='H07')
        def reserve(self,q):
            assert q==request
            if self.claims:
                raise RuntimeError('spent in control')
            self.claims+=1
            return self.receipt
        def reserved(self,e):
            assert e==entry
            return self.other
        def current(self,e,stage):
            assert e==event
            bad={'H15':'acquire','H21':'groups'}.get(self.case)
            return wire(dict(event=e,stage=stage,current=bad!=stage,exclusive=True))
        def take_once(self,e):
            assert e==event
            self.reads+=1
            stream=fake.open('rb',buffering=0)
            self.streams.append(stream)
            return stream
        def transfer(self,e):
            stream=self.desk.acquire(e)
            if self.case!='H25':
                return stream
            stream.close()
            alt=other.open('rb',buffering=0)
            self.streams.append(alt)
            return alt
        def delivered(self,e,fd,file_id):
            assert e==event and fd==self.streams[0].fileno() and file_id==generation
            return self.case!='H17'
        def whole_file_witnessed(self,e):
            return self.case!='H18'
        def original_groups(self,e):
            assert e==event
            self.maps+=1
            return b'{]\n' if self.case=='H19' else group
        def paired(self,e,fd,data):
            assert e==event and fd==self.streams[0].fileno() and data is group
            return self.case!='H20'

    def go(r,positive=False):
        # Replace external services only in the ephemeral test namespace.
        desk.guard131_q2=NS(check_split=r.split)
        if positive:
            child.ref=NS(SEEDS=ref.SEEDS,references=lambda *_:{seed:src},
                         basis=ref.basis,ENGINE=ref.ENGINE,DECISION=ref.DECISION,ORDER=ref.ORDER,
                         PLAN=ref.PLAN,ARM=ref.ARM)
            kw=dict(binding_bytes=raw,proof=proof,original_code=b'fixture',
                    review_bytes=b'fixture',endpoint=endpoint,provider=r.proxy,witness=r.witness)
            dev,pair=child.member(spec,seed,**kw)
            check('new Development',type(dev) is graph['native_dev_q'].Development,True)
            reject('H22',lambda:child.member(spec,seed,**kw))
        else:
            dev=child._Original(addr,b,proof,mpin,r.proxy,r.witness)
            pair=dev.attach(endpoint)
        actual=wire(dict(address,pid=address['pid']+1)) if r.case=='H01' else addr
        assert pair(actual,entry)==('no receiver','no attestor')
        assert dev.admit(scope,ref.PLAN,holder.FIELDS)==fixture_gate
        f=dev.acquire()
        try:
            assert f.read(len(body))==body
            f.seek(0)
            assert dev.groups() is group
        finally:
            f.close()
        if positive:
            reject('H23',lambda:pair(addr,entry))
            reject('H24',lambda:desk.HolderDesk(control=r,store=r).admit(request))
            reject('H27',lambda:r.desk.acquire(event))

    rig=Rig('ok')
    go(rig,True)
    check('one claim, descriptor and group buffer',(rig.claims,rig.reads,rig.maps),(1,1,1))
    check('only fixture descriptor closed',all(s.closed for s in rig.streams),True)
    for k in [*range(1,22),25,26]:
        case='H%02d'%k
        rig=Rig(case)
        reject(case,lambda:go(rig))
        check(case+' stream and group requests',(rig.reads,rig.maps),
              (int(k in (16,17,18,19,20,21,25)),int(k in (19,20))))
        check(case+' fixture streams closed',all(s.closed for s in rig.streams),True)


if __name__=='__main__':
    check('isolated tests',bool(sys.flags.isolated and sys.flags.dont_write_bytecode and
          not sys.flags.optimize and sys.platform=='linux'),True)
    paths=[Path(__file__),here/'PLAN_Q2.tsv',here/'ACCEPT_Q2.md',here/'basis_q2.json',
           here/'install_only_q2.sh',here/'MANIFEST_Q2.json']
    check('input count',len(sys.argv)-1,len(paths))
    _,planned,_,prior,shell,index=[one(p,pin) for p,pin in zip(paths,sys.argv[1:])]
    mpin=sys.argv[-1]
    inputs=json.loads(prior)
    plan={p['id']:p for p in csv.DictReader(io.StringIO(planned.decode()),delimiter='\t')}
    check('planned properties',len(plan),38)
    check('plan instrument',all(p['instrument']=='exercise_q2.py' and
          p['sha256']==sys.argv[1] for p in plan.values()),True)
    negative=[]
    delivery(*software())
    check('planned single-change cases',sorted(negative),sorted(plan))
    for p,pin in zip(paths,sys.argv[1:]):
        one(p,pin)
    print('PASS synthetic only, one graph, issuer/custodian proxies simulated, no site or IPC')
