"""Local administrative records and syntax only. No import of any candidate."""
from pathlib import Path
import ast,hashlib,re,json
D=Path(__file__).resolve().parent
T=D.parents[1]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text('utf-8-sig')
def check(label,a,b):
    print(label,'observed',a,'expected',b,'MATCH' if a==b else 'HOLD')
    if a!=b:raise ValueError(label)
x={}
for row in read(D/'PINS_AB.txt').splitlines():
    name,_,path,pin=row.split(' | ')
    f=T/path[3:]
    check(name,h(f),pin)
    x[int(name[1:])]=f
for j in (9,11,14):
    r=read(x[j+1]).splitlines()
    check(str(j)+' status',r[-1],'RESULT: PASS')
    check(str(j)+' receipt',r[1].split()[-1],h(x[j]))
for line in read(x[11]).splitlines():
    if re.match(r'C(2[4-9]|3[0-7]|4[34]) \|',line):
        k,_,a,z=line.split(' | ')
        check('original '+k,h(T/a[3:]),z)
for n in range(1,8):
    ast.parse(read(x[n]))
    print(x[n].name,'observed parsed expected PC syntax')
for i,j,rc in [(18,17,0),(22,20,255),(25,24,0),(31,29,0)]:
    m=json.loads(read(x[i]))
    check(str(i)+' host',m['host'],'10.4.42.241')
    check(str(i)+' command',h(x[j]),m['request_sha256'])
    check(str(i)+' shell normalized',read(x[i].with_name('request.txt'))==read(x[j]),True)
    check(str(i)+' rc (saved event)',m['rc'],rc)
    for name in ('stdout','stderr'):
        check(str(i)+' '+name,h(x[i].with_name(name+'.txt')),m[name+'_sha256'])
for j,i in ((21,20),(30,29)):
    t=read(x[j])
    check('118 script',re.search(r'SCRIPT_SHA256 (\w+)',t)[1],h(x[i]))
    check('118 transport',re.search(r'TOOL_SHA256 (\w+)',t)[1],h(x[36]))
    check('118 admin rc',t.split()[-1],'0')
for j in (19,21,23,26,30,32):
    for line in read(x[j]).splitlines():
        if line.startswith(('2026','LOCAL_SRC','ROUTE_LOCAL','NO_','RUNTIME','MODULE','ssh:','destination_exists','present densetnt','free block','parent_canonical')):print(j,line)
rows=[]
for j in (30,32):
    v=json.loads(next(l for l in read(x[j]).splitlines() if l.startswith('[{')))
    for r in v:
        check(r['path']+' ownership, device, rw ext4',r['mount'],True)
        check(r['path']+' own user/group',r['observed'],[[-1,'ESRCH'],[-1,'ESRCH']])
        print('observed',r['available'],r['free_inodes'],r['block'])
        rows.append(r)
for k in (3,2):
    n=3299254
    cap=[];space=[]
    for i,v in enumerate(rows[:2]):
        r=v['available']-(30-15*i)*10**9-i*896234890-512000000-k*5858*(v['block']-1)
        cap.append(r//(5845*k));space.append(r)
    lo,hi=max(0,n-cap[1]),min(n,cap[0])
    print('wave',k,'observed range',lo,hi,'expected lo<=hi','slack',sum(space)-k*n*5845)
    if lo<=hi:
        a=(n+cap[0]-cap[1])//2
        if lo+7472<=a<=hi-7472:
            print('target',a,'lower bounds',[(30-15*i)*10**9+space[i]-(c+3736)*5845*k for i,c in enumerate([a,n-a])])
b=rows[2]['block']
print('241 rounded',3*((3299254*2933+b-1)//b)*b,'plus index, reserve, overhead and other commitments')
# Inspect existing refusal text without submitting any command.
rule=next(line for line in read(x[35]).splitlines() if line.startswith('DENY ='))
print('saved wrapper rule',rule)
print('saved receiving line',[s for s in read(x[34]).splitlines() if 'shutdown' in s])
p=Path.home()/'.codex/sessions/2026/12/14/rollout-2026-12-14T20-16-31-01a2747b-aabd-7103-94aa-b78314d8e14e.jsonl'
print('input scan',p.name,'from 2026-12-16T14:11:00Z, lexical only, no expanded commands')
size=p.stat().st_size
with p.open('rb') as fp:
    i=0
    while fp.tell()<size:
        raw=fp.readline()
        i+=1
        z=json.loads(raw)
        if z['timestamp'][:19]<'2026-12-16T14:11:00':continue
        v=z.get('payload',{})
        if v.get('type') in ('custom_tool_call','function_call'):
            t=v.get('input') or v.get('arguments') or ''
            hits=re.findall(r'(?i)(?<![\w-])(?:remove-item|move-item|rm|rmdir|del|unlink|kill|pkill|chmod|sudo|scp|rsync|ssh|ssh_log.py|shutdown|send_message_to_thread|run cl1312_\w+)(?![\w-])',t)
            print(i,z['timestamp'],v.get('name'),hits)
        if v.get('type') in ('custom_tool_call_output','function_call_output') and 'REFUSED: denied word' in str(v.get('output','')):
            print(i,z['timestamp'],'refusal string present in output (including quoted code)')
print('cutoff',i,size)
