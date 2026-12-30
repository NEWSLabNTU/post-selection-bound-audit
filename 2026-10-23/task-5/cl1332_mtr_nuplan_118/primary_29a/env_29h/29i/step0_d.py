"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5020": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "C5021": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt",
  "a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"
 ],
 "C5012": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh",
  "0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5002": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "C5000": [
  "cl_mainline_coord_resume_20261226/takeover/RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "C5001": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_d.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    order=pair('C5020','C5021')
    me()
    pair('C5000','C5001')
    for k in ('C27','C1800','C4802','C5002','C5012'):raw(k)
    claims=[s.split(' | ') for s in order if re.match('^C[0-9]+ [|] ',s)]
    eq('r6 claims',len(claims),21)
    eq('r6 unique ids',len(set(row[0] for row in claims)),21)
    eq('r6 sha only',all(len(r)==4 and r[1]=='sha' and r[2].startswith('T5\\') and '..' not in r[2] for r in claims),True)
    stated={r[0]:[r[2][3:].replace('\\','/'),r[3]] for r in claims}
    for a,b in [('C27','C27'),('C1800','C1800'),('C4038','C4802'),('C4200','C5002'),('C4222','C5000'),('C4223','C5001'),('C4230','C5012')]:
        eq('r6 '+a,stated[a],pins[b])
    pins.update(stated)
    for k in stated:
        buf=raw(k)
        if k=='C4233':
            for v in buf.decode('utf-8-sig').splitlines():log('coord verification',v)
    pair('C4102','C4103')
    eq('wrapper',pins['C3895'][0],'cl131_post_seed2_tools/phase_b/ssh_log.py')
    eq('direct scope',all(x in order[4] for x in ['10.4.42.241','--script C4230 --timeout 90','P06_29I_241_DISKS_118']),True)
    log('scope',order[3])
    log('request',order[4])
    log('receipt',order[5])
    me()
    log('RESULT: PASS')
print('P06 r6 local step 0')
