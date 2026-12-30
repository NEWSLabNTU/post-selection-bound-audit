from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[16]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "810": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "4708": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
  "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
 ],
 "5110": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "5113": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
  "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
 ],
 "5114": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/deploy_q2.py",
  "f9a7216a09117e83c674f706e80a7a23afb2ecabbec402051b0e1d27cde3298b"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "7268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "7269": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "7309": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
  "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,inspect
from inspect import signature
for i in ref:raw(i)
import deploy_q2 as A
def reject(name,kind,message,f,*args):
    try:f(*args)
    except kind as exc:ck(name,str(exc),message)
    else:ck(name,'no rejection',message)
def sha(b):return hashlib.sha256(b).hexdigest()
home=R/'flat'
print('L1 parent-only payload, no site or business inputs')
pieces=A.package(T)
expected={Path(p).name:h for i,(p,h) in ref.items() if int(i) not in (5114,5110,1211,810)}
ck('exact bytes and set',{k:sha(b) for k,b in pieces.items()},expected)
ck('members',len(pieces),8)
bad=dict(pieces)
bad['live_q2.py']+=b' '
reject('one byte changed',ValueError,'Q2-deploy',A.verify_bytes,bad)
print('L2 new fixed runtime via unchanged foreground')
home.mkdir()
sizes=[]
for name,b in pieces.items():
    with (home/name).open('xb') as f:f.write(b)
    sizes.append(len(b))
    print('file',name,'observed',len(b),'expected',len(b),'sha',sha(b))
    ck('readback '+name,(home/name).read_bytes()==b,True)
pin=ref['5113'][1]
live=A.load_live(home,pin)
P,Q,W,E,J,M,K=live.load_parent(home)
ck('origin order',[Path(u.__file__).name for u in (P,Q,W,E,J,M,K)],
   ['parent_inproc.py','parent_q.py','client_q.py','events_p.py','join2.py','control_q2.py','kit_o.py'])
ctrl=P._load()
f=ctrl.f
owner=(live,str(home/'live_q2.py'),pin)
ck('original _which',f._which('NDPNet',owner) is live,True)
reject('runtime pin only',ValueError,'owner-version',f._which,'NDPNet',(live,owner[1],'x'+pin[1:]))
ck('supervise inputs',tuple(signature(live.supervise).parameters),('entry','digest'))
ck('no armed handle',live._NEXT,None)
reject('not bound',ValueError,'Q2-hold',live.supervise,None,None)
print('L3 holder inputs and original lists')
args='root entry_pair attempt bill table parent_map index approved_fields g witness terms trust grant_bytes grant_cap append account'.split()
ck('deploy call',list(signature(A.start).parameters),['parent_home','independent_pin']+args)
ck('live call',list(signature(live.run).parameters),['live_pin']+args)
for fun in (A.start,live.run):
    ck('mandatory keyword parameters',all(v.kind==v.KEYWORD_ONLY and v.default==v.empty for v in signature(fun).parameters.values()),True)
spec={k:object() for k in signature(A.start).parameters}
ck('plain call shape',set(signature(A.start).bind(**spec).arguments)==set(spec),True)
spec.pop('account')
try:signature(A.start).bind(**spec)
except TypeError as ex:ck('missing only account','account' in str(ex),True)
else:ck('missing only account','accepted','rejected')
bill,table=((T/ref[str(i)][0]).read_bytes() for i in (1211,5110))
slots,parents=J.shape(bill,table)
ck('five disjoint from three',(len(slots),len(parents),set(K.slots(bill).values())==slots),(5,3,True))
ck('three pinned inside parent',parents,{p:h for p,_,h in P._BILL})
ck('site runtime',(live.RT_NAME,live.RT_PIN),tuple(ref['810']))
ck('pins',(Q.CLIENT,Q.EVENTS,Q.RUNTIME,Q.JOIN),(ref['7268'][1],ref['4708'][1],ref['810'][1],ref['6714'][1]))
ck('role agreement',tuple(W.ROLES)==tuple(E.ROLES)==tuple(J.ROLES),True)
ck('scope args',tuple(signature(M.scope).parameters),('J','g','witness','terms','epoch','last_check_ns','grant_bytes'))
print('L4 added budget and topology')
unit=4096
ck('unreflected charge test only',A.measure(pieces,unit,frozenset()),(sum(((v-1)//unit+1)*unit for v in sizes),8))
reject('one unsupported credit',ValueError,'Q2-deploy',A.measure,pieces,unit,frozenset({'runtime_n.py'}))
print('logical payload',sum(sizes),'loader',(D/'deploy_q2.py').stat().st_size)
calls=[]
for k in (5113,5114):
    tree=ast.parse('\n'.join(raw(k)))
    calls.extend(n.func.attr for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute))
ck('single direct connection',tuple(calls.count(k) for k in ('enter','supervise','Popen','wait','_finish','bind')),(1,1,0,0,0,1))
ck('unused live path',not live._ONCE.locked() and not live._CALL.locked() and not Q._USED,True)
for i in ref:raw(i)
print('RESULT: PASS')
