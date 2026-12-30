from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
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
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "7761": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",
  "58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
 ],
 "7762": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt",
  "1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7868": [
  "cl_mainline_coord_resume_20261226/takeover/records/dt_reservation_29q5.json",
  "f9c458aa8874decdadc0b01a0d69866926988e39813492b5970a9ed04ab617d1"
 ],
 "7912": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q5_12866_live.py",
  "49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181"
 ],
 "7913": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866_live.py",
  "b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858"
 ],
 "7914": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_q5_12866_live.py",
  "fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2"
 ],
 "7918": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.py",
  "c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb"
 ],
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
 ],
 "7920": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_rebind_12866_live_result.txt",
  "bf038937adb7374e0a3a4192ca8f4e21fad1887bf8b8be8d2f66aa5444cdc16c"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import json,re,ast
def hide(s):
    s=re.sub('[a-fA-F0-9]{64}','<digest>',s)
    return re.sub(r'(?:/mnt/|/home/|[A-Za-z]:\\)\S+','<location>',s)[:220]
def pin(i):return ref[str(i)][1]
for i in [7912,7913,7914]:
    f=raw(i)
    for n,l in enumerate(f,1):
        if (i==7912 and (17<=n<=65 or n>=115)) or (i==7913 and (14<=n<=40 or n>69)) or (i==7914 and (7<=n<=81 or 120<=n<=179)):
            print(i,n,hide(l))
script='\n'.join(raw(7918))
for i in (7912,7913,7914,5245,5246,7761,7762,7868):
    ck('explicit pin C'+str(i),pin(i) in script,True)
for n,l in enumerate(raw(7919),1):
    q=json.loads(l)
    print('types', sorted((k,type(v).__name__) for k,v in q.items()))
    print('row fields',tuple(map(lambda v:type(v).__name__,q['row'])))
    for k,v in q['resources'].items():
        print('form',k,type(v).__name__,len(v) if type(v) in (str,list,dict) else '-',list(v) if type(v)==dict else '-')
for k in (7752,7914):
    for l in raw(k):
        if 'PINS=' in l:print(k,hide(l))
print('RESULT: PASS')
