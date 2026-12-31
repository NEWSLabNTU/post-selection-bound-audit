"""DenseTNT A01 administrative projection for the original coordinator's lock.

Authenticate this file independently before loading in a fresh Python 3.12 -IB
-X utf8. No network, lock, debit, writing, launch, grant or private lookup.
The original coordinator confirms slot, deployment, observer, placement, holder
costs, no withdrawal, settled old DT and complete current charges under lock.
The original holder verifies the independent echo and grant, both space checks,
its private attachment and real installation. Never expose the live terms.
"""
import json
import sys
import time
from pathlib import Path
from hashlib import sha256
from datetime import datetime
from types import ModuleType

D = Path(__file__).resolve().parent
T = D.parents[2]
Q = T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_31b02'
S = T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5'
H = T/'cl131_post_seed2_tools/phase_b/ssh_log/12876_10.4.42.241'
CELL, ATTEMPT, AUDIT = 'DenseTNT', 'P12_DT_31B02', 'P12_DT_31B_AUDIT02'
INDEX = '2a91adb1926020737c44ab43f701c2b9cf053bcb647f840fd20703965ad01ae8'
OLD = '497eeeb7a5c084ec0c5a36bb234b319dafc7933d3a116f1d4a16d859f955afd0'
OUT = 'bcf06c9c2e0e662c6ccc2d90adf91d6eb4457d6ed079b92cac5b5eec0ab50728'
META = '2bbf95a1c2e8a10482d603441fde01c72e2ec7685d3bef9ecbfe8008fd1703bc'
SCOPE = '58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4'
ACK = '1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd'
projection = '36cebe2d921db13a8cd33009f5f5ab9b8d4d4152e9520f6ee6d40d2802d18700'
placement = 'f014a126f9c037e8e26e6a2941ca7b7e34808a7905a6c9e61c0e04e187e08969'
stamp = 1798599291833056649
admit = int(datetime.fromisoformat('2026-12-31T11:13:30+08:00').timestamp())*10**9
end = int(datetime.fromisoformat('2026-12-31T14:30:00+08:00').timestamp())*10**9
last, expires = end-1, end+86400*10**9
G, M, unit = 1<<30, 1<<20, 4096
budget = (64*M,64)
extra = (4*4*M,4*128)  # P06, P09 and the two installations together, only once
peer = (192*M,384)


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(data):
    return sha256(data).hexdigest()


def checked(path, digest):
    need(path.resolve(strict=True)==path, 'location')
    data = path.read_bytes()
    need(sha(data)==digest, 'pin '+path.name)
    return data


def load(name, path, digest):
    m = ModuleType(name)
    m.__file__ = str(path)
    exec(compile(checked(path,digest), str(path), 'exec', dont_inherit=True),m.__dict__)
    return m


def tag(row):
    return sha(json.dumps(row,separators=(',',':'),allow_nan=False).encode())


# Old definitions for shared pins only. No prior DT allocator, charging or input.
old = load('dt_reference',D/'dt_book_29q_r2.py',OLD)
py, home = old.py, old.home
# 31B. No ND debit until disjoint release or adequate new room. System available excludes resident usage; no current ND memory debit.
# Carry disk allowances only. Tags bind live observations, not future actions.
other = (('f43044eddbbf6245de8ecfc3cc0f38bd01aa12d2eec3e7c0ba0306368b51e894',6*G,0,64*M,64),
         ('54574a756d39cf14f965e061b1d315c45aa9423bd8e65b7a8a505bc5f0b5018b',6*G,0,64*M+peer[0]+extra[0],64+peer[1]+extra[1]))
gen = tag((CELL,ATTEMPT,AUDIT,2,INDEX,OUT,META,SCOPE,projection,placement,
           stamp,admit,end,tuple(range(10,16)),16,32*G,budget,peer,extra,other))
ref = tag((CELL,10,gen))
net = tuple(sum(row[i] for row in other) for i in (3,4))


def _source():
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode
         and __debug__ and sys.version_info[:2]==(3,12),'runtime')
    for i,row in zip((13019,13018),other):
        a=json.loads(checked(H.parent/(str(i)+'_10.4.42.241')/'stdout.txt',row[0]))
        need(a['state']=='RUNNING' and a['attempt']==('AB29KFAST01' if i==13019 else 'WF30P01'),'active')
    for k in ('qdesk','qpre','auth','l12858so','l12859so'):
        old.raw(k)
    need(json.loads(old.raw('epin').splitlines()[-1])['python_sha256']==py,'python')
    checked(S/'HANDOFF_P12_29Q5_r2.md',SCOPE)
    need(checked(S/'CLAIMS_HANDOFF_P12_29Q5_r2.txt',ACK).splitlines()[-1]==b'RESULT: PASS','review')
    index=json.loads(checked(Q/'records/control.json',INDEX))
    need((index['attempt'],index['audit'],index['software'])==
         (ATTEMPT,AUDIT,'P12_DT_INSTALL_31B02'),'business')
    for path,digest in (*index['files'].values(),):
        checked(Q/'work'/path,digest)
    for path,digest in index['roles']:
        checked(T/path,digest)
    checked(D/'dt_book_29q5.py','24d17f3e2024e1573f0744f1abea7fbd53fbb1526dfa3c049363b31fd127a15f')
    def part(name):
        path,digest=index['files'][name]
        return Q/'work'/path,digest
    b=load('dt_binding_31b02',*part('binding_31b02.py'))
    need(b.KEY==(CELL,'control-supervise',ATTEMPT,AUDIT,2),'sequence')
    return b,part


def reservation():
    """Independent expected echo, never an actual debit."""
    return dict(row=(CELL,86400,32*G,stamp,end),ref=ref,generation=gen,
        placement=placement,cpu=10,admitted_ns=admit,last_check_ns=last,
        expires_ns=expires,resources=dict(available=58473353216,
        commitments=[list(t[:3]) for t in other],cores=6000000,tasks=16,threads=16,
        scratch=64*M,quota=64*M,free_bytes=193689026560-net[0],inodes=64,
        free_inodes=128,allocated_bytes=32*G,wall_ns=86400*10**9))


def _projection(b,now):
    need(admit<=now<end,'admission')
    desk=b.desk
    f,rx=old.mod('dtenv'),old.mod('mb')
    stdout=checked(H/'stdout.txt',OUT)
    stderr=checked(H/'stderr.txt',sha(b''))
    meta=json.loads(checked(H/'meta.json',META))
    request=old.raw('ma')
    pkt=rx.receive(desk.resource,request,stdout,stderr,meta,0,12876)
    data=pkt['frame']
    s,h=data['sample'],data['home']
    need((pkt['projection_sha256'],data['placement'],s['end_ns'],pkt['unit'])==
         (projection,placement,stamp,unit) and placement!=old.placement and
         (data['uid'],h['root'],h['device'],h['inode'])==home,'scope')
    need(set(range(10,16))<=set(data['affinity']) and s['quota_microcores']>=6000000 and
         (s['pid_headroom'] is None or s['pid_headroom']>=16),'parallel')
    need(net==(336*M,1024) and old.ref not in {v[0] for v in other}
         and sum(r[1]-r[2] for r in other)==12*G,'charges')
    ob=b.offer(generation=gen,placement=placement,ref=ref,cpu=10,threads=16,
        admitted_ns=admit,last_check_ns=last,expires_ns=expires,frsize=unit,
        other_bytes=32*M,other_inodes=32,scratch=64*M,inodes=64,
        owner_costs_checked=True,deployment_bound=True,observer_bound=True)
    core=dict(generation=gen,home=home,placement=placement,sampled_ns=stamp)
    control=dict(**core,raw_sha256=projection,same_scope=True,scope_evidence=SCOPE,
        expires_ns=end,spare_cpu_ids=tuple(range(10,16)),available=s['usable_bytes'],spare_microcores=6000000,
        spare_tasks=16,commitment_evidence=sha(Path(__file__).read_bytes()),commitments=other,
        booked=(),quota=None)
    finite=dict(**core,purpose=f.PURPOSE,remaining=(64*M,128),
        limits={k:(None,None) for k in f.ROLES},unit=unit,stdout_sha256=OUT,
        costs={CELL:(ref,budget,(0,0))})
    binding=dict(request_sha256=rx.REQUEST,number=12876,stdout_sha256=OUT,
        projection_sha256=projection,unit=unit,generation=gen)
    d=f.choose_29q(desk,rx,submitted=request,stdout=stdout,stderr=stderr,
        meta=meta,wrapper_rc=0,expected_number=12876,binding=binding,control=control,
        now_ns=now,ready=(ob,),finite=finite)
    echo=reservation()
    need(d.choice is not None and d.external=='UNKNOWN' and d.outstanding==net
         and d.usable==(64*M,128) and d.budgets==((CELL,ref,budget,(0,0)),)
         and d.choice[2]=={CELL:echo},'selection')
    desk.committed(d.choice,CELL,echo,now)
    return d,echo


def allocation():
    b,_=_source()
    return (b,*_projection(b,time.time_ns()))


def for_holder(grant):
    """As in 29Q r2. Only under actual lock after the independent public order,
    true ledger confirmation and committed independent echo comparison.
    Caller must authenticate the separate private annex before handoff.
    """
    b,part=_source()
    d,echo=_projection(b,time.time_ns())
    terms=load('dt_terms_31b02',*part('dt_terms_31b02.py'))
    template=json.loads(checked(*part('REQUEST_DENSE_ENTRY_29N.json')))['template']
    template.update(interpreter=py,grant=grant,generation=gen,cpu=10,admitted_ns=admit,
                    expires_ns=expires,resources=echo['resources'])
    approved=b.port.dt.e.raw(template)
    now=time.time_ns()
    need(admit<=now<end,'handoff time')
    return b,terms.terms(b.port,choice=d.choice,echo=echo,grant=grant,python_pin=py,
        now_ns=now,approved=approved,control_pin=sha(approved),frsize=unit,
        other_bytes=32*M,other_inodes=32)


