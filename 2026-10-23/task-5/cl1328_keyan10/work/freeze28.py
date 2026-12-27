from base28 import *
import time,os
P=R/'cpu28'
W=P/'wf24'
d=R/'callback'
owner=B/'OWNER_WF28.txt'
request=B/'REQUEST_WF_CL1328_r2.md'
receipt=authenticated(9770)
prep=authenticated(9767)
pin='00b8d4e717b01202306deac76c857bc88f46184bed77b8cf12e9fe9c83b08183'
assert h(owner)=='464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6'
assert h(request)=='cefdc5b876a7d0e1daca7089464af500e3bf4a945f0ee63fcf120bfa12c2edad'
assert sha(receipt)=='f5b69ffc2dc0093b732a14e2d08eb9a931694059c1a998549cfec5b9548250db'
assert json.loads(t(log(9770,'meta.json')))['request_sha256']==h(R/'final28.sh')
def rows(k):return [json.loads(s.split(' ',1)[1]) for s in receipt.decode().splitlines() if s.startswith(k+' ')]
def row(k):
 a,=rows(k)
 return a
assert row('C2_EXCEPTION')['ruling']==h(owner) and row('C2_EXCEPTION')['status'] is None
assert row('PREDECESSOR')==row('PANES')['coordinator'] and row('PREDECESSOR')['literal_blank'] is True
assert row('OBSERVATION_END')['observation_rc']==0 and row('ADMIN_FAULT')=={'normalized':[]}
assert row('LOCKS')['failures']==[] and row('RECONCILED')['pins']==39 and row('RECONCILED')['wait_count']==6
assert len(rows('STEP'))==6 and len(set(s['exit_sha'] for s in rows('STEP')))==6
for i,s in enumerate(rows('STEP')):
 assert s['wait']['rc']==0 and s['seed']==20261006+i//2 and s['tally']['windows']==5858 and s['tally']['actions']==148468
a,=[v for v in prep.splitlines() if v.startswith(b'{"archive"')]
assert sha(a+b'\n')==pin and json.loads(a)['issued'] is False
man=h(P/'MANIFEST.json')
assert man==json.loads(a)['manifest']=='e16248750c11894729d1b994c28d33740bd8d8d74cf184a303a2435f2379687c'
for k,v in json.loads(t(P/'MANIFEST.json')).items():assert h(P/k)==v
draft=json.loads(t(W/'WF_AB_DRAFT.json'))
code=json.loads(t(W/'WF21.json'))['code']
assert sha(wire(code))==draft['A']['code'] and h(W/'WF21_tree.zip')==draft['A']['zip_sha256']
with zipfile.ZipFile(W/'WF21_tree.zip') as z:
 assert len(z.namelist())==len(code)==81 and all(sha(z.read(k))==v for k,v in code.items())
for k,v in draft['references'].items():assert h(T/k)==v,k
assert all('PASS' in t(i) for i in (L/'review.txt',L/'installreview.txt',L/'grantreview.txt',Z/'cpupass.txt'))
def stamp(f,r):
 with f.open('xb') as g:g.write(wire(r));g.flush();os.fsync(g.fileno())
 assert f.read_bytes()==wire(r)
 print(f.name,h(f),r['ns'])
if __name__=='__main__':
 now=time.time_ns()
 assert now>row('OBSERVATION_END')['at_ns']
 x=R/'freeze28.json'
 stamp(x,dict(ns=now,authority=h(owner),request=h(request),O=sha(receipt),observer_exit=0,C2_exit=None,scope='freeze_three',release=False,science=h(T/'cl1308_keyan10/wf/MODULE_WOMD_v0_6_CL1308.txt'),registration=h(T/'cl1311_keyan10/FREEZE_WF_CL1311.md'),A=draft['A'],code=code,reader=h(W/'WF_AB_DRAFT.json'),manifest=man,prepared=pin,review=h(L/'grantreview.txt'),handler=h(d/'handler27.py'),receiver=h(d/'receive27.py')))
 stamp(R/'timestamp28.json',dict(ns=time.time_ns(),freeze=h(x),source='research10 UTC epoch ns after fsync and readback',prior_O_end=row('OBSERVATION_END')['at_ns'],prior_science='9d45bd3c5a91d261275ee6e5f0204dab41aec850'))
