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
Q = T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_dt_q13r'
S = T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5'
H = T/'cl131_post_seed2_tools/phase_b/ssh_log/13034_10.4.42.241'
CELL, ATTEMPT, AUDIT = 'DenseTNT', 'P12_DT_31B03', 'P12_DT_31B_AUDIT03'
INDEX = 'e97bbdfee1a3154e4faf60a20ac68a287e1472ca2da5416069c334c4bf37b529'
OLD = '497eeeb7a5c084ec0c5a36bb234b319dafc7933d3a116f1d4a16d859f955afd0'
OUT = 'c518a178a5323f58cdede907190feed6a2ae6d6112c9b7372de230497fe4c742'
META = '5c67209bb51be8e28ba064c3e2313ec6c68ff4e0a6b4fd05caffe7993f9ed06d'
SCOPE = '58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4'
ACK = '1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd'
projection = '5d7d4a2200a6d8bd0a05d2fdad631f4cf1b3750658443b25c075e551c9823d06'
placement = '73c16f92c07d419d40f59d8fa319193126584a3fd1d481c46d47231a6f20c45c'
stamp = 1798701595513183381
admit = int(datetime.fromisoformat('2026-12-31T15:20:08+08:00').timestamp())*10**9
end = int(datetime.fromisoformat('2026-12-31T19:00:00+08:00').timestamp())*10**9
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
# The three earlier DT attempts, WF and AB have exited. Charge ND's full memory, including any part already resident.
# Disk only: retain the original two 64 MiB and 64-node allowances, plus peer and extra.
other = (('90393f82978f3d4874346c7af841d30beb8c45bd94ee105fef4954d804bdc80c',32*G,0,128*M+peer[0]+extra[0],128+peer[1]+extra[1]),)

gen = tag((CELL,ATTEMPT,AUDIT,2,INDEX,OUT,META,SCOPE,projection,placement,
           stamp,admit,end,tuple(range(10,16)),16,32*G,budget,peer,extra,other))
ref = tag((CELL,10,gen))
net = tuple(sum(row[i] for row in other) for i in (3,4))


def _source():
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode
         and __debug__ and sys.version_info[:2]==(3,12),'runtime')
    checked(D/'P12_ND_29Q13_31F_debit.json',other[0][0])
    nd=json.loads(checked(D/'P12_ND_29Q13_31F_register.json','b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336'))
    need(nd['cpu']==16 and nd['resources']['allocated_bytes']==32*G,'ND booked')
    for k in ('qdesk','qpre','auth','l12858so','l12859so'):
        old.raw(k)
    need(json.loads(old.raw('epin').splitlines()[-1])['python_sha256']==py,'python')
    checked(S/'HANDOFF_P12_29Q5_r2.md',SCOPE)
    need(checked(S/'CLAIMS_HANDOFF_P12_29Q5_r2.txt',ACK).splitlines()[-1]==b'RESULT: PASS','review')
    index=json.loads(checked(Q/'records/control.json',INDEX))
    need((index['attempt'],index['audit'],index['software'])==
         (ATTEMPT,AUDIT,'P12_DT_INSTALL_31B03'),'business')
    for path,digest in (*index['files'].values(),):
        checked(Q/'work'/path,digest)
    for path,digest in index['roles']:
        checked(T/path,digest)
    checked(D/'dt_book_29q5.py','24d17f3e2024e1573f0744f1abea7fbd53fbb1526dfa3c049363b31fd127a15f')
    def part(name):
        path,digest=index['files'][name]
        return Q/'work'/path,digest
    b=load('dt_binding_31b03',*part('binding_31b03.py'))
    need(b.KEY==(CELL,'control-supervise',ATTEMPT,AUDIT,2),'sequence')
    return b,part


def reservation():
    """Independent expected echo, never an actual debit."""
    return dict(row=(CELL,86400,32*G,stamp,end),ref=ref,generation=gen,
        placement=placement,cpu=10,admitted_ns=admit,last_check_ns=last,
        expires_ns=expires,resources=dict(available=109405720576,
        commitments=[list(t[:3]) for t in other],cores=6000000,tasks=16,threads=16,
        scratch=64*M,quota=64*M,free_bytes=161045520384-net[0],inodes=64,
        free_inodes=128,allocated_bytes=32*G,wall_ns=86400*10**9))


def _projection(b,now):
    need(admit<=now<end,'admission')
    desk=b.desk
    f,rx=old.mod('dtenv'),old.mod('mb')
    stdout=checked(H/'stdout.txt',OUT)
    stderr=checked(H/'stderr.txt',sha(b''))
    meta=json.loads(checked(H/'meta.json',META))
    request=old.raw('ma')
    pkt=rx.receive(desk.resource,request,stdout,stderr,meta,0,13034)
    data=pkt['frame']
    s,h=data['sample'],data['home']
    need((pkt['projection_sha256'],data['placement'],s['end_ns'],pkt['unit'])==
         (projection,placement,stamp,unit) and placement!=old.placement and
         (data['uid'],h['root'],h['device'],h['inode'])==home,'scope')
    need(set(range(10,16))<=set(data['affinity']) and s['quota_microcores']>=6000000 and
         (s['pid_headroom'] is None or s['pid_headroom']>=16),'parallel')
    need(net==(336*M,1024) and old.ref not in {v[0] for v in other}
         and sum(r[1]-r[2] for r in other)==32*G,'charges')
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
    binding=dict(request_sha256=rx.REQUEST,number=13034,stdout_sha256=OUT,
        projection_sha256=projection,unit=unit,generation=gen)
    d=f.choose_29q(desk,rx,submitted=request,stdout=stdout,stderr=stderr,
        meta=meta,wrapper_rc=0,expected_number=13034,binding=binding,control=control,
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
    terms=load('dt_terms_31b03',*part('dt_terms_31b03.py'))
    template=json.loads(checked(*part('REQUEST_DENSE_ENTRY_29N.json')))['template']
    template.update(interpreter=py,grant=grant,generation=gen,cpu=10,admitted_ns=admit,
                    expires_ns=expires,resources=echo['resources'])
    approved=b.port.dt.e.raw(template)
    now=time.time_ns()
    need(admit<=now<end,'handoff time')
    return b,terms.terms(b.port,choice=d.choice,echo=echo,grant=grant,python_pin=py,
        now_ns=now,approved=approved,control_pin=sha(approved),frsize=unit,
        other_bytes=32*M,other_inodes=32)


