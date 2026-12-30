from pathlib import Path
from hashlib import sha256
from types import ModuleType
from datetime import datetime
import time
def checked(path,pin):
    b=Path(path).read_bytes()
    assert sha256(b).hexdigest()==pin
    return b
def module(name,path,pin):
    m=ModuleType(name)
    m.__file__=str(Path(path).resolve(strict=True))
    exec(compile(checked(path,pin),m.__file__,"exec"),m.__dict__)
    return m
F=module("ndframe","cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866.py","e7b2adcae945c5c910211f9069109594ca4dd330c6a669124baf3a8ec0ec09fd")
B=F.B
meta=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/meta.json","711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e")
out=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt","be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b")
err=checked("cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
scope="58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",scope)
assert checked("cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt","1303182744ac3755f488395bcc750d31f720cb064051137151663f6003f813cd").splitlines()[-1]==b"RESULT: PASS"
end=int(datetime.fromisoformat("2026-12-30T00:30:00+08:00").timestamp())*10**9
frame,summary=F.receive(number=12866,stdout=out,stderr=err,meta_raw=meta,wrapper_rc=0,stdout_pin="be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b",meta_pin="711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e",end=end,scope_evidence=scope,limits={k:(None,None) for k in B.finite.ROLES})
print(summary)
print("memory margin before additional",summary["usable_bytes"]-sum(r[1]-r[2] for r in B._base)-B.TREE-8*B.G)
print("No debit or launch")

# The illustrative end above was copied from the original local desk check.
# It is not a release. No production ledger or operator action in this test.
import json,sys
D=Path(__file__).resolve().parent
assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
for name,ref in zip(('nd_rebind_12866_plan.txt','nd_rebind_12866_test.py'),sys.argv[1:]):
    checked(D/name,ref)
    print(name,ref)
assert len(sys.argv)==3
oldbook=checked(D/'nd_book_29q.py','c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f')
oldadapter=checked(D/'nd_frame_29q5.py','89ae06581636fdd046d6827da81a153c2abb91b8164c58dd9c20dc2c8f8d3fc7')
assert checked(D/'nd_check_12866_first.txt','3ab5d0ec370ba8c447d429c39c29fd95fcce1e8d84133eeb642a19f7bb1d1f47').strip().endswith(b'ValueError: identity')
assert checked(D/'nd_check_12866.py','142ec1521a2f661fc000f685a7d624507c83661ec2b63a6ac96f454e2f53f7b5')
newbook=checked(D/'nd_book_29q5_12866.py',F.BOOK_PIN)
i,j=newbook.index(b'def _placement('),newbook.index(b'def _receipt(')
rewound=(newbook[:i]+newbook[j:]).replace(b'_placement(frame)',b'dt.placement').replace(b'_placement(f)',b'dt.placement')
assert rewound==oldbook
assert Path(F.__file__).read_bytes()==oldadapter.replace(b'nd_book_29q.py',b'nd_book_29q5_12866.py').replace(b'c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f',F.BOOK_PIN.encode())
print('scope of change: one measured-location selector and five lookups; new adapter path/pin only')

# Predeclared delta: accept original Q5 only with one change to its B pin.
# Use a synthetic offer, no debit and no install. Reject changed rss component.
Q5=Path('cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5')
call=checked(Q5/'CALL_Q5.txt','f6761839481eb9f4d87e71c12351f95b33791f9a15c6db47b7c2226eaf033b06')
oq=checked(Q5/'issue_q5.py','36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67')
alias=D/'nd_issue_q5_12866.py'
rev='d0f9e09f883acbe78e54b28efc66b451937e471faba513ce72dfee00cd651298'
oldpin=b'c5cce54414cd62178b81a87428b3c03da1c52b07aa1a47d572a5ef1449b8b51f'
assert oq.count(oldpin)==1 and checked(alias,rev)==oq.replace(oldpin,F.BOOK_PIN.encode())
Q=module('issue_q5_new_frame',alias,rev)
print('Q5: byte-identical except B pin')

old,oldq=B._receipt(B.frame12860())
new,newq=B._receipt(frame)
loc='88d449940caeeaae8aad0042fbdf14bb0433de42a46191d7e99444730dac1410'
assert old['placement']!=loc==new['placement'] and B._placement(frame)==loc
for group,keys in (
    ('root','host uid affinity effective_quota commitments'),
    ('home','root device inode'),
    ('quota','device inode fs policy status'),
    ('sample','version state visible_levels affinity_count quota_microcores pid_headroom soft_limits')):
    a,b={'root':(old,new),'home':(old['home'],new['home']),'quota':(oldq,newq),
         'sample':(old['sample'],new['sample'])}[group]
    assert all(B._same(a[k],b[k]) for k in keys.split())
    print(group,keys,'equal')
assert B.frame12860().unit==frame.unit==4096
assert new['sample']['usable_bytes'] - 88*(1<<30) == 1631207424
print('first refusal retained; only administrative sample and synthetic desk inputs below')
p,q=Q.open_plan(B,frame,additional=(),attempt='synthetic-control-only',admitted_ns=time.time_ns(),
             evidence=B.pin(b'not-a-real-ledger'))
decision=Q.choose(B,p,q,rows=dict(other_control=(1<<25,0,32,0),other_private=(1<<24,0,18,0)),
           directory_and_metadata_bytes=1<<20,max_decimal_digits=4300,
           owner_costs_checked=True,deployment_bound=True,observer_bound=True)
s,offers,by_cell=decision.choice
assert q['placement']==s.placement==offers[0].placement==by_cell[B.CELL]['placement']==loc
assert decision.external=='UNKNOWN' and decision.binding[1]==loc
assert q['generation']==p.generation==decision.generation and q['cpu']==23
print('same new location: proposal, quote, supply, offer, choice, binding. Quota UNKNOWN')
def reject(f):
    try:
        B._receipt(f)
    except ValueError as e:
        print('rejected',str(e))
    else:raise AssertionError('reject')
reject(frame._replace(scope_evidence=B.dt.P['hrq'][1]))
reject(frame._replace(meta_raw=frame.meta_raw+b' '))
def changed(key):
    d=json.loads(frame.stdout)
    if key=='placement':d['frame'][key]=old['placement']
    else:d['frame']['sample']['usable_bytes']-=4096
    payload=B.receiver.wire(d)
    m=json.loads(meta)
    m['stdout_sha256']=B.pin(payload)
    return frame._replace(stdout=payload,meta_raw=B.receiver.wire(m),projection=B.pin(B.receiver.wire(d['frame'])))
reject(changed('placement'))
reject(changed('usable_bytes'))
# Synthetic independently created expected fields only. Not an allocation record.
terms,unused=Q.handover(B,p,decision,B.reservation(p))
Q.check_terms(q,terms)
assert 'rss_limit' not in terms['chosen'][0]
assert terms['confirmed_row']==('NDPNet',86400,32<<30,1798556861737118148,end)
bad=dict(terms,chosen=(dict(terms['chosen'][0],rss_margin=1),))
try: Q.check_terms(q,bad)
except ValueError: print('changed RSS rejected')
else: raise AssertionError('rss')
print('Q5 simulated open_plan/choose/handover/check_terms PASS')
print('RESULT: PASS. No actual authorization, debit, access or launch.')
