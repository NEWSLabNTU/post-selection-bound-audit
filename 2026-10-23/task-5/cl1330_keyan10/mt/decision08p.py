"""Research10: bind the three non-resource facts to the actual 139 challenge. Offline."""
from pathlib import Path
import hashlib,json,os,re
d=Path(__file__).resolve().parent
t=d.parents[1]
p=t/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
def H(b):return hashlib.sha256(b).hexdigest()
def C(x):return (json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n').encode()
def need(v):
    if not v:raise ValueError('inconsistent decision evidence')
def read(f,h):
    b=f.read_bytes()
    need(H(b)==h)
    return b
def put(f,b):
    with f.open('xb') as o:
        need(o.write(b)==len(b));o.flush();os.fsync(o.fileno())
    need(f.read_bytes()==b)
    print(f.name,H(b))
dec='bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb'
owner='aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2'
msg='4e80a72d49d57a5a80ead6a72a90b43372d6dd49762cfe000724c1be82b42fea'
run='MT139-CL1311-07-a01'
nxt='MT139-CL1311-08-a01'
chain='8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0'
b=read(p/'challenge.json',msg)
z=json.loads(b)
need(C(z)==b and z['run']==run and z['next_run']==nxt and re.fullmatch('[0-9a-f]{64}',z['nonce']))
o=read(p/'challenge.out','4c43e35e6e3af136be010d5f0e66a6992c03ff4b43422e59cc0a1fe6daa0b695')
need(o.splitlines(keepends=True)[1]==b and not (p/'challenge.err').read_bytes() and json.loads((p/'challenge.status').read_bytes())[2]==0)
tr=json.loads(read(p/'transfer.json','ba93a716e61256f628c1a990af3cb9f9784c4c5959c0924dfb4c8bff2493ec6c'))
read(d/'REVIEW08P.txt','703dfad44f1a48d72eab5745d8e32f9d027113069da9e3d13aa8c52d5d454433')
need(tr['review08']==H((d/'REVIEW08P.txt').read_bytes()) and tr['issue08']=='UNUSED' and tr['pc']=='RETIRED')
read(d/'OWNER08P_r2.txt',owner);read(d/'DECISION_07B.md',dec)
read(d.parent/'records/contrast30.txt','d003e42e1558f93d580bf9241c9dba52f450a11759882244207289fd3a091814')
read(d.parent/'records/interpret06_310.txt','248f9ab0a2634eac5af7d63e46352198939128ce9452ab92aaf084730c79f812')
a=json.loads(read(p.parent/'final07b/receipt07b13.out','af41d276c08396080a46a56eff52dc62ce8eccec7cdd9de3f2e60b2674f5303e').splitlines()[1])
need(a['state']=='SEALED' and a['C_exit']==1 and a['C_end']=='UNKNOWN' and a['release'] is False)
need(a['receipt']==z['closed']==tr['supplement'] and not a['census']['hold_N4'])
need(z['delta']==tr['delta']==H((p/'auto139/DELTA.tsv').read_bytes()) and z['package08']==tr['package08']==H((p/'overlay/PACKAGE.sha256').read_bytes()))
q=z['exception']
need(q['closed']==z['closed'] and q['science07']=='NOT_ACCEPTED' and q['common']=='UNRESOLVED' and q['production_only'] is True)
need(q['basis']==tr['scope']=='PRODUCTION_ONLY_PENDING_CAUSE' and q['C_exit']==1 and q['C_end']=='UNKNOWN')
need(q['request08']==dec and q['ruling']==owner and q['transfer']==tr['transfer'])
event=dict(peer='10.4.42.139',run=run,start='fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf',
 release='c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d',candidate=z['delta'],terminal='EXCEPTION_07B',next_run=nxt,journal='/home/thsxw/'+run+'.CL1330_08/journal')
need(H(C(event))==z['event'] and H(C(dict(review=q)))==z['review'])
s=C(dict(challenge=msg,run=run,review=z['review'],closed=z['closed'],science07='NOT_ACCEPTED'))
facts=C(dict(chain=chain,run=nxt,common='UNRESOLVED',prior_closed=z['closed'],science06='NOT_ACCEPTED'))
common=C(dict(challenge=msg,run=nxt,common='UNRESOLVED',science_sha=H(s),facts_sha=H(facts)))
folder=d/'decision08p'
folder.mkdir()
for name,raw in [('science07',s),('common',common),('facts06',facts)]:put(folder/(name+'.json'),raw)
print('No slot in these records. No release. No transfer.')
