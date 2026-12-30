"""P12_DT_29P01. Deterministic administrative projection only. No station or file writes.
The coordinator holds and charges the slot. No raw control outside original custody.
Under original 3.12 -IB, verify file pin and independent signed order before use."""
import sys, time, json, importlib.util
from pathlib import Path
from hashlib import sha256
from datetime import datetime
D=Path(__file__).resolve().parent
T=D.parents[2]
P={
 "dreq": ["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/REQUEST_DENSE_ENTRY_29N.json","4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"],
 "dtprep": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/binding_q.py",
  "f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2"
 ],
 "dtport": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/port_p.py",
  "0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94"
 ],
 "dtso": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/software_p.json",
  "60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c"
 ],
 "qdesk": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "qpre": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "dtenv": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py",
  "881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9"
 ],
 "mb": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
  "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
 ],
 "ma": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
  "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
 ],
 "l12860so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/stdout.txt",
  "a03b38e6784c60e290674c96b76cde0def3a15af886248eba7426c076e66938b"
 ],
 "l12860se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "l12860ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/meta.json",
  "91eac58d9e61eb318b05b4f3d2357aef6e81350ef19b186537b2cb35ce777dff"
 ],
 "l12858so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12858_10.4.42.241/stdout.txt",
  "de055f58cf907756bcfc35591fb68573e11b0d38f8a6b3fc05f41bcc6185f15b"
 ],
 "l12859so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12859_10.4.42.241/stdout.txt",
  "a0cfabc28808bbbb2916bca956e1e4b635601cbbbccc2397f009db0f8383a78b"
 ],
 "dtready": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "dtFit": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/junction_o/fit_junction.py",
  "184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548"
 ],
 "dterms": [
  "cl_mainline_coord_resume_20261226/takeover/records/dt_terms_q.py",
  "2b24bb8c4aae3344c60cd9c81eaee2755bc4780442c3a5a99b2af06115528cc0"
 ],
 "epin": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stdout.txt",
  "a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47"
 ],
 "adminq": [
  "cl_mainline_coord_resume_20261226/takeover/records/admin_29q01.txt",
  "189a71123b7efca9d2dfb84c7c097563fdb5233243325cb3c68b6a22212111bf"
 ],
 "auth": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "dtpa": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/HANDOFF_DT_PRECHECK_29Q.md",
  "e039f0ba692ea2278c413456e0b58122fd4e303e44eac213100646d646a4ff05"
 ],
 "hrq": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/HANDOFF_118_29Q.md",
  "07b46c344048ba4deb2c821e38eb9faa466beb4845592af595ec2feb4bbafbea"
 ]
}
def need(b,name):
    if not b:raise ValueError(name)
def sha(x):return sha256(x).hexdigest()
def raw(key):
    rel,h=P[key]
    path=T/rel
    x=path.read_bytes()
    need(path.resolve()==path and h==sha(x),key)
    return x
def mod(key):
    path=T/P[key][0]
    spec=importlib.util.spec_from_file_location("dispatch_"+key,path)
    a=importlib.util.module_from_spec(spec)
    exec(compile(raw(key),str(path),"exec"),a.__dict__)
    return a
def ns(t):return int(datetime.fromisoformat("2026-12-29T"+t+"+08:00").timestamp())*10**9
G=1<<30
M=1<<20
stamp=1798554338956852539
admit=ns('22:31:00')
end=ns("23:25:00")
last=end-1
expires=end+86400*10**9
unit=4096
projection='f7c58dec0bc71d451a7a85c579a833dc8bead8b80b89a85b5bb4d15bf3086b2d'
py='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
gen=sha(('P12_DT_29P01/12860/'+P['adminq'][1]).encode())
ref=sha(('DT/22/'+gen).encode())
placement='4f1b355177afab3aff6a26e29e36c313a2a93ca12eead17f64a85918cde5f5d5'
home=(1000090,'/home/thsxw',2065,33751041)
budget=(64*M,64)
# Net engineering allowances for remaining increases, not peak-RSS credits.
other=tuple((P[k][1],8*G,0,64*M,64) for k in ('l12858so','l12859so'))
def reservation():
    return dict(row=('DenseTNT',86400,32*G,stamp,end),ref=ref,generation=gen,
                placement=placement,cpu=22,admitted_ns=admit,last_check_ns=last,
                expires_ns=expires,resources=dict(available=96366329856,
                commitments=[list(t[:3]) for t in other],cores=1000000,tasks=8,threads=8,
                scratch=64*M,quota=64*M,free_bytes=193709731840-128*M,inodes=64,
                free_inodes=128,allocated_bytes=32*G,wall_ns=86400*10**9))
def allocation():
    for k in P:raw(k)
    need(json.loads(raw('epin').splitlines()[-1])['python_sha256']==py,'exe')
    need(b'ACCEPTED_CHECK 64' in raw('adminq'),'check')
    f=mod("dtenv")
    rx=mod("mb")
    b=mod('dtprep')
    desk=b.desk
    now=time.time_ns()
    need(admit<=now<end,'admission')
    ob=b.offer(generation=gen,placement=placement,ref=ref,cpu=22,threads=8,
        admitted_ns=admit,last_check_ns=last,expires_ns=expires,frsize=unit,
        other_bytes=32*M,other_inodes=32,scratch=64*M,inodes=64,
        owner_costs_checked=True,deployment_bound=True,observer_bound=True)
    core=dict(generation=gen,home=home,placement=placement,sampled_ns=stamp)
    meta=json.loads(raw('l12860ma'))
    control=dict(**core,raw_sha256=projection,same_scope=True,scope_evidence=P['hrq'][1],
        expires_ns=end,spare_cpu_ids=(22,),available=96366329856,spare_microcores=1000000,
        spare_tasks=8,commitment_evidence=sha(Path(__file__).read_bytes()),commitments=other,
        booked=(),quota=None)
    finite=dict(**core,purpose=f.PURPOSE,remaining=(64*M,128),limits={k:(None,None) for k in f.ROLES},
        unit=unit,stdout_sha256=P['l12860so'][1],costs={'DenseTNT':(ref,budget,(0,0))})
    binding=dict(request_sha256=P['ma'][1],number=12860,stdout_sha256=P['l12860so'][1],
                 projection_sha256=projection,unit=unit,generation=gen)
    decision=f.choose_29q(desk,rx,submitted=raw('ma'),stdout=raw('l12860so'),stderr=raw('l12860se'),
             meta=meta,wrapper_rc=0,expected_number=12860,binding=binding,control=control,
             now_ns=now,ready=(ob,),finite=finite)
    need(decision.choice is not None and decision.external=='UNKNOWN','resource')
    echo=reservation()
    desk.committed(decision.choice,'DenseTNT',echo,now)
    return b,decision,echo
def for_holder(grant):
    # Call once in a fresh original interpreter only after signed real handover.
    b,d,echo=allocation()
    r=mod('dterms')
    now=time.time_ns()
    approval=raw('dreq') if 'dreq' in P else None
    need(approval is not None,'source')
    template=json.loads(approval)['template']
    template.update(interpreter=py,grant=grant,generation=gen,cpu=22,admitted_ns=admit,
                    expires_ns=expires,resources=echo['resources'])
    approved=b.port.dt.e.raw(template)
    terms=r.terms(b.port,choice=d.choice,echo=echo,grant=grant,python_pin=py,
        now_ns=now,approved=approved,control_pin=sha(approved),frsize=unit,
        other_bytes=32*M,other_inodes=32)
    return b,terms
if __name__=='__main__':
    need(len(sys.argv)==2 and sha(Path(__file__).read_bytes())==sys.argv[1],'self')
    b,d,echo=allocation()
    need(b.port.dt.increment(frsize=unit,other_bytes=32*M,other_inodes=32)==dict(scratch=42995712,inodes=42),'cost')
    for size in (1,M):
        chk=b.port.k.compare(frsize=unit,extra_bytes=32*M,extra_nodes=32,ceiling_bytes=64*M,ceiling_nodes=64,resources=echo['resources'],control_bytes=size)
        need(chk["fit"] and chk['margins']['before_control'][1]==63 and chk['margins']['worker_lower_margin'][1]==29,'two-stage')
        old=b.port.k.compare(frsize=unit,extra_bytes=32*M,extra_nodes=32,ceiling_bytes=64*M,ceiling_nodes=64,resources=dict(echo['resources'],free_inodes=64),control_bytes=size)
        need(not old['fit'] and old['margins']['worker_lower_margin'][1]==-35,'old-rejection')
        print('inodes: credit cap=128 committed=64 earlier fail -1/-35 corrected 63/29',size)
    print('DenseTNT projection 12860 cpu 22 tasks 8 single 32GiB 86400s 64MiB 64nodes unknown_external')
    print('exact_echo',d.choice[2][b.CELL]==echo,'work_bytes',d.choice[1][0].work_bound_bytes)
    print('denied_other_cells',tuple(d.choice[2])==(b.CELL,),'no_station_no_control_no_launch')
