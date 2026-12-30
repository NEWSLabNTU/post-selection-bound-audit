"""Keep the signed 29Q r3 step-zero contradiction. No business or approval call."""
from pathlib import Path
import sys,hashlib,json,datetime
D=Path(__file__).resolve().parent
T=D.parents[7]
basis={
 "dispatch": [
  "cl_mainline_coord_resume_20261226/takeover/DT_CONTROL_ONCE_29Q_r3.md",
  "481db7e2e3908b6409967802c9ee6ef2049d6d6674a00b011aae3e60fa0ed1c6"
 ],
 "receipt": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_CONTROL_ONCE_29Q_r3.txt",
  "04b36b438bd78095bb368e6b11be89b1e2ea470eb75c7c341195c87873088728"
 ],
 "C7294": [
  "cl_mainline_coord_resume_20261226/takeover/records/dt_book_29q.py",
  "63b93e60a2e3aead7868a9e8f26e0848bc3f9685465479ea26af9f75a154d580"
 ],
 "C7279": [
  "cl_mainline_coord_resume_20261226/takeover/records/dt_terms_q.py",
  "2b24bb8c4aae3344c60cd9c81eaee2755bc4780442c3a5a99b2af06115528cc0"
 ],
 "C7282": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/startup_room.py",
  "9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae"
 ],
 "C7095": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/junction_o/fit_junction.py",
  "184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548"
 ],
 "C7224": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "C7225": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py",
  "881bdf616cf40131d3bf8fb5be2e1970e311475d61f21477e9152c182a8d46b9"
 ],
 "C7267": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "C7219": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/binding_q.py",
  "f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2"
 ],
 "C7222": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/port_p.py",
  "0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94"
 ],
 "C7223": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/software_p.json",
  "60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c"
 ],
 "C7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
obs=[]
def eq(k,a,b):
    obs.append(dict(key=k,observed=a,expected=b))
    if a!=b:raise ValueError(k)
def main():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])
    sources={}
    for k,(v,h) in basis.items():
        buf=(T/v).read_bytes()
        eq(k,sha(buf),h)
        sources[k]=buf.decode('utf-8-sig').splitlines()
    eq('tail',sources['receipt'][-1],'RESULT: PASS')
    eq('pair',sources['receipt'][1],'draft sha256 after fill: '+basis['dispatch'][1])
    sys.path.insert(0,str(D))
    import binding_q as b
    b.port.z.flags()
    p=b.port.p
    user=p.s.owner()
    domain=p.private_root(user)
    support=domain.with_name(domain.name+'_support')
    folder=support/'prefix_29q'
    with p.held(support,user),p.held(folder,user),p.held(folder/'records',user):
        rec=folder/'records'
        p.write(rec/'node_r3.pre',p.jsonb(dict(action='step zero only; preserve dispatch conflict, no issuer call',
            sources=basis,observed=obs,time=datetime.datetime.now().astimezone().isoformat(),
            expected='both projected node headrooms must be nonnegative; no retry or emission')),user)
        use={'C7294':[135,136,149,179,181],'C7279':[46,47,48,49,50,51,52],
             'C7282':[24,25,28],'C7095':[30,36],'C7224':[88],'C7225':[116,123,159],'C7267':[183]}
        lines={k:{i:sources[k][i-1] for i in sub} for k,sub in use.items()}
        eq('reservation','inodes=64,' in lines['C7294'][135] and 'free_inodes=64,' in lines['C7294'][136],True)
        eq('extra','other_inodes=32' in lines['C7294'][181],True)
        eq('room','avail-inodes-1' in lines['C7282'][24] and 'avail-inodes-3-other_inodes' in lines['C7282'][25],True)
        eq('terms','room["fit"]' in lines['C7279'][51],True)
        eq('after',sha(Path(__file__).read_bytes()),sys.argv[1])
        p.write(rec/'node_r3.post',p.jsonb(dict(original=lines,comparisons=obs,admission=[
            dict(when='before',observed=64-64-1,expected_minimum=0),
            dict(when='worker',observed=64-64-3-32,expected_minimum=0)],
            decision='HOLD before for_holder; unconsumed; no change to fit or prior',physical='not inferred')),user)
if __name__=='__main__':
    try:main()
    except BaseException:print('STOP RECORD');sys.exit(1)
    print('HELD R3 NODE CONFLICT PRE_ISSUE')
