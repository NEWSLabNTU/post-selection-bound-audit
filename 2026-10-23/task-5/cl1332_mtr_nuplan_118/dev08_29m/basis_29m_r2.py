"""Dev 08 29M item 2. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[1]
pins={
 "C7100": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "C7101": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "C7102": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_29m.py",
  "c97d1d7a10ac3c5751979911c39de8bff7b7b11456c2efd34cf6abdb1de9fd81"
 ],
 "C7103": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_29m.txt",
  "14a4999d53fdde3670a0d18e97d826a161cf8f7b98b5e2fc459bf28574e9ad32"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "C5523": [
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
  "2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/basis_29m_r2.txt').open('x',encoding='utf-8') as out:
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
    me()
    order=pair('C7100','C7101')
    raw('C7102')
    eq('prior',lines('C7103')[-1],'RESULT: PASS')
    for k in ('C13','C27','C1800','C4038','C4622','C5523'):raw(k)
    decision=pair('C5520','C5521')
    answer=lines('C5525')
    log('order item 2',order[6])
    for n,row in enumerate(answer,1):log('appointment',n,row)
    for n,row in enumerate(decision,1):
        if row.startswith('~~~claims') or row.startswith(chr(96)*3+'claims'):break
        if row.startswith('#'):log('section',n,row)
    me()
    log('RESULT: PASS')
print('29M references, decision with second receipt, owner text only.')
