from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Source',session)

s=rec/'scan_resource_stop.py'
b=s.read_bytes()
say('source',s,len(b),sha(b))
for i,x in enumerate(b.splitlines(),1):
    if i in (54,55,56,57,58,59):say(i,len(x),repr(x[:130]),repr(x[-200:]))
    try:x.decode('utf8')
    except UnicodeDecodeError as e:say(i,'codec',str(e),e.start,repr(x[max(0,e.start-60):e.end+60]))
say('path',rec/'scan_resource_stop.txt',(rec/'scan_resource_stop.txt').exists())
say('directory command',r'Get-ChildItem -LiteralPath .\records -Filter scan_resource_stop.*')
say(list(rec.glob('scan_resource_stop.*')))
for tape in ('scan_resource_stop.py','resource_raw.txt','check_resource.txt'):
    say(tape,sha((rec/tape).read_bytes()))
with session.open('rb') as f:
    for i,line in enumerate(f,1):
        if i<=32748:continue
        if b'fb7e7a' in line and b'Non-UTF-8 code' in line and b'call_output' in line[:260]:
            say('session tool output',i,sha(line),line.decode())
        if '收到首证停报，认可你按第92行停下'.encode() in line and b'call' not in line[:200]:
            say('dispatch source',i,sha(line))
            msg=line.decode()
            say(msg[msg.index('收到首证停报'):msg.index('不用真实材料。')+len('不用真实材料。')] if '不用真实材料。' in msg else msg[:320])
say('after',sha(src.read_bytes()))
