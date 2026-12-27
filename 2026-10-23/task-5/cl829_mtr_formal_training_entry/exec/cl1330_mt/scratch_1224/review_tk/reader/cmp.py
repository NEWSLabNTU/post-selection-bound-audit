import json,hashlib
B='D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/'
def flat(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items(): yield from flat(v,p+'/'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from flat(v,p+'/%d'%i)
    else: yield p,x
def load(f):
    b=open(B+f,'rb').read(); return hashlib.sha256(b).hexdigest(),dict(flat(json.loads(b)))
s1,a=load('first_read_s_donor/RELEASE_CANDIDATE_MTR_WOMD_20261225.json')
s2,b=load('first_read_two_kept/RELEASE_CANDIDATE_MTR_WOMD_20261225_r2.json')
print(s1,len(a)); print(s2,len(b))
for k in sorted(set(a)|set(b)):
    if a.get(k)!=b.get(k): print(k,'|',a.get(k),'->',b.get(k))
print([k for k,v in b.items() if v=='TO_BE_FILLED' or v is None])
for k,v in b.items():
    if k.startswith(('/valid','/expires','/science_lock','/owner','/registration','/root','/spare')): print(k,v)
# where every line of the old files now stands
import difflib
for f in ['staged_r11.py','seed41.py','check_records42.py','joint41.py','store41.py']:
    x=open(B+'first_read_s_donor/code/'+f,encoding='utf-8').read().split('\n'); y=open(B+'first_read_two_kept/code/'+f,encoding='utf-8').read().split('\n')
    m={}
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if t=='equal': print(f,'old',i1+1,'-',i2,'shift',j1-i1)
        else: print('   ',f,t,'old',i1+1,i2,'new',j1+1,j2)
