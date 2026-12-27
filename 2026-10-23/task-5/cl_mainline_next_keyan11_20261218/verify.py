"""python -IB cl_mainline_next_keyan11_20261218/verify.py
Read local published summaries, source and administrative receipts only.
No imports of production code. UTC+8 projections use same-host deltas.
"""
from datetime import datetime,timedelta
from pathlib import Path
from hashlib import sha256
import re, json, zipfile, sys
H=Path(__file__).resolve().parent
T=H.parent
def read(p):return (T/p).read_text('utf-8-sig')
def digest(p):return sha256((T/p).read_bytes()).hexdigest()
print('Python',sys.version.split()[0],'stdlib. Estimates only, no randomization.')
freeze=json.loads(read('cl1328_keyan10/wf/freeze28.json'))
p='cl1327_keyan10/cpu/wf24/WF21_tree.zip'
assert digest(p)==freeze['A']['zip_sha256']
print('WF archive verified',digest(p))
with zipfile.ZipFile(T/p) as z:
    for part,keep in [('readers39/native',[129,135,144,148]),('readers39/cl298_core',[153,155,275,278,292,293,299,350,353,356,370,373,379]),('readers39/cl245_core',[61,63,64,65]),('descriptive',[21,40,41,50,51,53])]:
        path='wf16/'+part+'.py'
        data=z.read(path)
        h=sha256(data).hexdigest()
        assert h in str(freeze)
        print(path,h)
        for i in keep:print(i,data.decode('utf-8-sig').splitlines()[i-1].strip())
wf=json.loads(read('cl_mainline_next_after1328_20261218/WF_SUMMARY_ONLY.txt').splitlines()[2].split(' ',3)[3])
print('WF WOMD seed empty nonempty-skip active')
for s,row in wf['support']:
    assert sum(row)==5858 and row[0]==2611
    print(s,*row)
w,=[x[5] for x in wf['core'] if x[4]=='W2' and len(x[3])==3]
print('All windows S rate, eligible S rate, W2 full, W2 eligible (descriptive)',sum(r[2] for s,r in wf['support'])/(3*5858),sum(r[2] for s,r in wf['support'])/(3*3247),w,w*5858/3247)
z=json.loads(read(H/'consult/RECEIPT_MODELS.json'))
assert z['model']=='claude-fable-5-2' and z['complete'] and z['status']==200
for k,f in [('answer','ANSWER_MODELS.md'),('question','QUESTION_MODELS.md'),('request','request.json')]:
    assert z[k+'_sha']==digest(H/'consult'/f)
print('Methods response',z['model'],z['end'],z['answer_sha'])
a=read(H/'SITE241.txt');b=read(H/'SITE139.txt')
admin=json.loads(next(l for l in a.splitlines() if l.startswith('{"absent":')))
fmt=lambda x:x.strftime('%m-%d %H:%M')
print('K6',admin['status'],'release',admin['released'],'hours since cache, not G',(admin['at_ns']-admin['cache']['at_ns'])/3.6e12)
print('Host memory GiB, minimum gap GiB',admin['host_memavailable_bytes']/2**30,(107045211160-admin['host_memavailable_bytes'])/2**30)
marks={int(k):(int(stamp),int(v)) for k,stamp,v in re.findall(r'^mark (\d+) (\d+) (\d+)',a,re.M)}
last,part=marks[5562]
orig=read('cl131_post_seed2_tools/phase_b/ssh_log/9769_10.4.42.241/stdout.txt')
assert 'mark 5323 1797587675954123159 1203070' in orig
done=2866008+(part-1203070)
n=3150786
base=datetime.fromisoformat(a[:25])
print('06 done, remaining, sample, speed, compute, plus 2 hours if accepted')
for k in [5362,5512]:
    sec0,v0=marks[k]
    r=(part-v0)*1e9/(last-sec0)
    end=base+timedelta(seconds=(n-done)/r)
    print(done,n-done,5562-k,round(r,4),fmt(end),fmt(end+timedelta(hours=2)))
print('139 C7 done, speed, C7 compute, 08 ready if same speed plus 6.605h F/receipt allowance')
v7=int(re.search(r'^C_COUNT 3142 (\d+) other 0',b,re.M)[1])
life=int(re.search(r'^ *4126006 +2496744 +\w +(\d+)',b,re.M)[1])
t7=datetime.fromisoformat(b[:25])
prev=read('cl829_mtr_formal_training_entry/exec/cl1312_139/c1312018_139.out')
ts0,v0=map(int,re.findall(r'^C_COUNT (\d+) 2841 (\d+)',prev,re.M)[-1])
t1=int(re.findall(r'^(\d{19})$',b,re.M)[-1])
for mode,r in [('since 2841',(v7-v0)*1e9/(t1-ts0)),('since process start',v7/life),('slower',8.824)]:
    e=t7+timedelta(seconds=(n-v7)/r)
    print(mode,v7,round(r,4),fmt(e),fmt(e+timedelta(seconds=n/r,hours=6.605)))
