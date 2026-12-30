"""Administrative correction only. No import of any experiment or test implementation."""
from pathlib import Path
import difflib,hashlib,json,runpy,sys
from itertools import islice
sys.stdout.reconfigure(encoding='utf-8')
here=Path(__file__).resolve().parent
stem='HANDOFF_29J_B3_FIXED'
src=here/(stem+'.md')
ref=here/('CLAIMS_'+stem+'.txt')
dst=here/(stem+'_R2.md')
rcpt=here/('CLAIMS_'+stem+'_R2.txt')
save=here/'records/fixed_r2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def eq(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit('stop '+k)
def put(p,data):
    with p.open('xb') as f:f.write(data)
print('administrative script',sha(Path(__file__)),sys.argv[1])
eq('intake',sha(here/'intake.py'),'d4310db260ad6c2e9d984ec5cf3b852882f7c2dc7e86050290a37b77a6aed3df')
env=runpy.run_path(str(here/'intake.py'))
eq('original draft',sha(src),'ac5b8f3cf11d5d0f3969c92d4ac0f085510c706d43d80bcdf21f60844f39f81b')
eq('original refusal',sha(ref),'8f4b61eebead2fe8bc03491821be76851ae9c24578cbb9b20259fe4183d9fdc3')
eq('original raw',sha(here/'records/fixed/gate.txt'),'f878fd77397309f67beb3082edc8c1350b937bddfdc6ef331d0ffc165396e60e')
eq('original time entry',sha(Path(str(src)+'.nowfill')),'b4d7338ce00ac061161f768b4e7d26f259fddde1b727af35cae0f80cf1f2dbc3')
fail=ref.read_text('utf8').splitlines()
eq('refused digest',fail[1],'draft sha256 after fill: '+sha(src))
eq('original outcome',fail[-1],'RESULT: REFUSE')
eq('all refusal positions',[int(x.split(':')[0].split()[1]) for x in fail if x.startswith('line ')],[16,23,28,28])
eq('reasons',sum('expectation without claim tag' in x for x in fail),4)
lines=src.read_bytes().splitlines(keepends=True)
bindings={}
for l in lines:
    if b' | sha | ' in l:
        key,_,path,h=l.decode().strip().split(' | ')
        eq('unique '+key,key in bindings,False)
        bindings[key]=here.parent/path[3:]
        eq(key,sha(bindings[key]),h)
eq('claim count',len(bindings),34)
eq('effective dispatch',bindings['C33'],env['d'])
eq('adjacent receipt',bindings['C34'],env['r'])
thread=Path(sys.argv[2])
eq('thread',thread.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
with thread.open('rb') as f:record=json.loads(next(islice(f,1278,1279)))
print('instruction source',thread,1279,record['timestamp'])
order=record['payload']['output']
for text in ('<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>','仅准修正文证，不复跑','另版仅补16、23、28行四句同行依据并列差异',sha(env['d']),sha(env['r'])):
    eq('authority '+text,order.count(text),1)
# This bounded read is of the signed document and the previous public plan and report alone.
for key,ix in [('C1',[245,330]),('C5',[22,24]),('C7',[20])]:
    rows=bindings[key].read_text('utf8').splitlines()
    for k in ix:print('public evidence',key,k,rows[k-1])
for k in ('C22','C23','C26'):
    rows=bindings[k].read_text('utf8').splitlines()
    for row in rows:
        if any(s in row for s in ('windows 0 sum','windows 1 sum','windows 2 sum','COMPLETE fixed','EXIT 0','premise rows','Cutoff excludes')):print('existing evidence',k,row)
patches=[
 (16,b'values and elapsed time.',b' [C22]'),
 (23,b'Both sums closed exactly at the window level.',b' [C22][C24]'),
 (28,b'only that in-progress self-entry in C28.',b' [C25][C26][C28]'),
 (28,b'No expected local output for the fixed check is missing.',b' [C18][C19][C21][C22][C23][C24]')]
revised=lines.copy()
for n,fragment,tag in patches:
    eq('unique clause '+str(n),b''.join(lines).count(fragment),1)
    eq('target line '+str(n),lines[n-1].count(fragment),1)
    revised[n-1]=revised[n-1].replace(fragment,fragment[:-1]+tag+b'.')
eq('changed lines',[i for i,(a,b) in enumerate(zip(lines,revised),1) if a!=b],[16,23,28])
eq('original timestamp unchanged',revised[3],lines[3])
eq('claims intact',revised[29:]==lines[29:],True)
diff=b''.join(difflib.diff_bytes(difflib.unified_diff,lines,revised,src.name.encode(),dst.name.encode(),n=0))
def inventory():
    return sorted(p.name for p in here.glob('*'+stem+'*'))
wanted=[src.name,ref.name,src.name+'.nowfill']
if sys.argv[1]=='prepare':
    eq('only original documents',inventory(),sorted(wanted))
    eq('new output directory absent',save.exists(),False)
    save.mkdir()
    put(save/'authority.txt',order.encode())
    put(save/'changes.diff',diff)
    put(dst,b''.join(revised))
elif sys.argv[1]=='close':
    eq('unique corrected pair',inventory(),sorted(wanted+[dst.name,rcpt.name]))
    env['receipt'](dst,rcpt)
    eq('new receipt bindings',sum(x.endswith(' | MATCH') for x in rcpt.read_text('utf8').splitlines()),34)
    print('receipt sha',sha(rcpt))
else:raise ValueError(sys.argv[1])
eq('retained instruction', (save/'authority.txt').read_bytes()==order.encode(),True)
eq('retained difference',(save/'changes.diff').read_bytes()==diff,True)
eq('only four inserted references',dst.read_bytes()==b''.join(revised),True)
for f in (save/'changes.diff',save/'authority.txt',dst):print('sha256',f,sha(f))
print('DOCUMENT CHECK COMPLETE',sys.argv[1])
