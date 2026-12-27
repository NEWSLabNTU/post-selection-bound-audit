"""PC provenance and administrative scan. No candidate import, tests or remote activity."""
import sys, json, re, hashlib
from pathlib import Path
from datetime import datetime, timezone, timedelta
root=Path.cwd()
here=Path(__file__).resolve().parent
dest=here/'records'
dest.mkdir(exist_ok=True)
out=(dest/'evidence.txt').open('x',encoding='utf-8')
def emit(*a):print(*a,file=out,flush=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(name,observed,expected):
    emit(name,'observed',observed,'expected',expected)
    if observed!=expected:raise SystemExit('STOP '+name)
emit('Taipei',datetime.now(timezone(timedelta(hours=8))).isoformat(),'script',sha(Path(__file__).read_bytes()))
src={}
pins={}
for line in (here/'sources.txt').read_text(encoding='utf-8').splitlines():
    tag,_,rel,h=line.split(' | ')
    k=int(tag[1:])
    src[k]=root/rel[3:]
    pins[k]=h
def doc(i):return src[i].read_text(encoding='utf-8-sig')
for k in src:
    eq('C%02d'%k,sha(src[k].read_bytes()),pins[k])
for i,j in [(1,2),(5,6),(12,13)]:
    eq('receipt '+str(j),doc(j).splitlines()[-1],'RESULT: PASS')
    eq('document '+str(i),doc(j).splitlines()[1].split()[-1],pins[i])
for i,jj in [(1,[3,4,5,30]),(3,[11,28]),(4,[7,8,9,10]),(5,[12,32]),(12,[15,16,17,18,19,20,21,23,28,29]),(25,[26,27])]:
    for j in jj:eq('C%d cites C%d digest'%(i,j),pins[j] in doc(i),True)
for i in (15,16,17):
    b=json.loads(doc(i))
    eq('draft system',b['system'],20261006+i-15)
    for j,member in [(19,'cl449/realbind.py'),(22,'cl449/supervisor.py'),(23,'cl449/worker.py')]:
        eq(member,b['code'][member],pins[j])
    eq('device triple',[b['runtime'][k] for k in ('cuda_visible_devices','device','device_name')],['0','cuda:0','NVIDIA GeForce RTX 5090'])
    eq('unissued',b['labels']['unlock_sha256'],'UNBOUND')
eq('prior receipt',doc(14).splitlines()[172],'RESULT: PASS (0 failed)')
events=[json.loads(l) for l in doc(11).splitlines()[29:39]]
eq('stand-in binding',events[8]['binding'],pins[32])
eq('prior exits',[r['rc'] for r in events if r['event']=='exit'],[0,0])
eq('prior terminal',events[9]['event'],'done')
emit('Prior evidence retained in ADMIN_241 L30-39. No new rehearsal.')
out.close()
# Codex function-call scan limited to this dispatch. No tool outputs reproduced.
log=Path('C:/Users/12254/.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl')
pat=r'(?<![.\w])(?:rm|del|mv|rmdir|remove-item|move-item|unlink|sudo|kill|pkill|reboot|shutdown|ssh|scp|rsync|apply_patch|write_text|write_bytes|rename|replace|mkdir|add30|ret30|send_message_to_thread)(?![.\w])'
with (dest/'scan.txt').open('x',encoding='utf-8') as stream:
    print(log,'CL1330 tool requests, tokens, no variable expansion',file=stream)
    start=None
    with log.open('rb') as transcript:
        for n,line in enumerate(transcript,1):
            if start is None:
                if pins[1].encode() not in line:continue
                start=n
            a=json.loads(line)
            v=a.get('payload',{})
            if a.get('type')!='response_item' or v.get('type') not in ('custom_tool_call','function_call'):continue
            s=v.get('input',v.get('arguments',''))
            print(n,v.get('name'),sha(s.encode())[:12],re.findall(pat,s,re.I),file=stream)
    print('rows',start,n,'If start missing use manual inventory. Excludes later gate and delivery.',file=stream)
