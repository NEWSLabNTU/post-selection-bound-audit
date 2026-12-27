from pathlib import Path
from hashlib import sha256
from datetime import datetime
import subprocess, json, re
D=Path(__file__).resolve().parent
T=D.parent
dirn='CL1330_Wayformer_nuPlan_7b_supplement_v2'
td=T/'cl1330_keyan10/wf/approval22/timestamp_pc01'
st=td/'staging'/dirn
p='PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md'
d='d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438'
o=json.loads((D/'OWNER_PUSH_WF7B_V2_20261222.json').read_bytes())
q=json.loads(o['item']['content'][0]['text'].splitlines()[1])[0]
assert o['item']['type']=='userMessage' and d in q['question'] and q['answer']=='批准 v2 及上述两件私有登记，保留 T 两带'
sha=lambda b:sha256(b).hexdigest()
f=(D/p).read_bytes()
assert len(f)==11706 and sha(f)==d and '入向保留率 T 及第六节两带' in f.decode()
x={p:f,'SHA256SUMS':(d+'  '+p+'\n').encode('ascii')}
assert sha(x['SHA256SUMS'])=='da402c978ed016b06f453bb3133f894322d26a2b5e44f352bd4d16151fcfee65'
assert st.resolve()==st and {a.name for a in st.iterdir()}==x.keys()
for k,b in x.items():
 a=st/k
 assert a.is_file() and a.resolve()==a and a.read_bytes()==b
 print('PAIR',dirn+'/'+k,len(b),sha(b))
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(T/'cl141_timestamp_repo/repo'),*args],timeout=12).decode().strip()
url='https://github.com/YatmingLuk/agent-selection-audit-registrations.git'
base='9d45bd3c5a91d261275ee6e5f0204dab41aec850'
assert git('remote','get-url','--all','origin')==git('remote','get-url','--push','--all','origin')==url
assert git('rev-parse','HEAD')==base and git('symbolic-ref','HEAD')=='refs/heads/main'
assert not git('status','--porcelain=v1','--untracked-files=all') and not git('ls-tree',base,'--',dirn)
assert sha((td/'visibility01.txt').read_bytes())=='7b6f6e5b1bfe41e88505300afcc990374b744a2796c249d1a22cd6aacf0c50fc'
print('PC admin',url,'main',base,'local clean, paths absent. Remote state to recheck.')
print('User message',o['item']['id'],'T included, administrative scope only')
print('Verified offline',datetime.now().astimezone().isoformat())
