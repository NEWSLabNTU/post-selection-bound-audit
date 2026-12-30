from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[19]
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
 "5175": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/verify_q4.py",
  "08f6147f1b39ecc121456d2e7296befa9e0bcde054c05390e697d9dcc6d3b143"
 ],
 "5199": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "6714": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
  "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
 ],
 "7406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/control_joint.py",
  "c184e9dcff045a6000564af3f680a1ff106ac155ab1f28de978d308b0b01811e"
 ],
 "7595": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q.py",
  "c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f"
 ],
 "7673": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/issue_q4.py",
  "6b23774ce231c5e56b7938df918b4a5075b3dc145a120a1d7b80401d4a2b77d7"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
from difflib import unified_diff
a,b=raw(7673),raw(5199)
ck('original index',a[172].strip(),"and same(task['rss_limit'],32<<30) and same(task['scratch'],192<<20)")
old=(T/ref['7673'][0]).read_bytes()
new=(T/ref['5199'][0]).read_bytes()
want=old.replace(b"    task=terms['chosen'][0]\n",
    b"    task=terms['chosen'][0]\n"
    b"    parts=tuple(task.get(k) for k in ('source','other_inputs','fit_draw_retained',\n"
    b"                                      'processes_allocator','rss_margin'))\n"
    b"    need(all(type(n) is int and n>0 for n in parts))\n").replace(b"task['rss_limit']",b"sum(parts)")
ck('all bytes after permitted delta',new==want,True)
delta=list(unified_diff(a,b,fromfile='../issue_q4.py',tofile='issue_q5.py',lineterm=''))
ck('single hunk',sum(l.startswith('@@') for l in delta),1)
p=R/'issue_q5.diff'
with p.open('x',encoding='utf-8',newline='\n') as f:
    f.write('\n'.join(delta)+'\n')
print('diff SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
print(*delta,sep='\n')
for i,words in [(5175,('task=dict(cell=', 'terms=dict(confirmed_row=')),(7595,('def proposal','def reservation','def _current','def frame12860','expires_ns','admitted_ns','additional=')),(6714,('def members','valid_until_ns','valid_from_ns','confirmed_row','admitted_ns')),(7406,('def scope','valid_until_ns','valid_from_ns','confirmed_row','admitted_ns'))]:
    for n,line in enumerate(raw(i),1):
        if any(w in line for w in words): print(i,n,line)
print('RESULT: PASS')
