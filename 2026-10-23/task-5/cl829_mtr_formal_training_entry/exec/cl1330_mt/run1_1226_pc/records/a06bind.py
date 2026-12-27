from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import ast,os
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md'
b=f.read_bytes()
ck('supplement',sha(b),'106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff')
ck('step0 transcript',sha((rec/'a06step0.txt').read_bytes()),'4124562ee7224b2d146a35f3bb12876f59d10b2a1b8a0d0d14f704358653a31d')
refs={}
pins={}
for line in b.decode('utf-8-sig').splitlines():
    a=line.split(' | ')
    if len(a)==4 and a[1] in ('sha','exec'):
        key=a[0];p=root/a[2][3:]
        ck(key+' '+str(p),sha(p.read_bytes()),a[3])
        refs[key]=p
        pins[key]=a[3]
ck('source count L96-187 less L160-162',len(refs),89)
for k,j in [('C17','C16'),('C19','C18'),('C64','C63'),('C08','C02'),('C105','C104')]:
    rows=refs[k].read_text('utf-8-sig').splitlines()
    ck(k,rows[-1],'RESULT: PASS')
    ck(k+' '+j,pins[j] in '\n'.join(rows),True)
for n,r in [(16,6),(18,8),(19,9)]:ck('plan line '+str(n),'R1.P'+str(r)+' ' in refs['C63'].read_text('utf-8-sig').splitlines()[n-1],True)
carrier=ast.literal_eval(next(n.value for n in ast.parse(refs['C67'].read_bytes()).body if isinstance(n,ast.Assign) and n.targets[0].id=='pins'))
for k,tag in [('C03','0003'),('C69','once')]+[('C'+str(k),'0001') for k in range(110,116)]:
    p=refs[k]
    ck(k+' carrier',carrier[p.name],pins[k])
    ck('unused marker '+p.name+' '+tag,os.path.lexists(rec/('wire_'+p.name+'_'+tag+'.txt')),False)
ck('local FIRST_READ_PACE','FIRST_READ_PACE' in os.environ,False)
v=json.loads(refs['C92'].read_bytes())
ck('owner',v['owner_ruling']['sha256'],pins['C16'])
ck('seeds',v['seeds'],[20261006,20261007,20261008])
ck('attempt',v['attempt'],1)
x=json.loads(refs['C108'].read_text('utf8').splitlines()[-1])
ck('06 handover',(x['release'],x['seed'],x['exit_rc'],x['points'],x['opened'],x['read_again'],x['at']),(pins['C92'],'20261006',0,[True]*4,True,0,'2026-12-26T21:29:46+0800'))
for k in ('C109','C122'):
    ck(k+' rc',json.loads(refs[k].read_bytes())['rc'],0)
for k in ('C16','C63','C124','C107'):
    lines=refs[k].read_text('utf-8-sig').splitlines()
    for s in (lines[:23] if k in ('C16','C63') else lines[-10:]):
        if 'later times are off' not in s:say(k,s)
say('Codex current handoff only (01a2747b-2e5c-7e52-aacc-9b289c34a491): no SSH or shared log access, no start. Manual scope before 241 return, no historical paging helper.')
say('Step0: 1 dispatch/premise, 2 local mandate, precedent and bindings, 3 display helper recovery; no new test cases per L16. New PC tool files: records/a06step0.py, a06display_diagnostic.py, a06display_r2.ps1, a06bind.py, their same-stem transcripts.')
for a in [rec/'a06step0.py',rec/'a06display_diagnostic.py',rec/'a06display_r2.ps1',src]:
    pat=r'(?i)^\s*(?:remove-item|move-item|clear-content|stop-process|del|rm|rmdir|mv|kill|sudo|ssh|scp|git\s+(?:clean|push|reset))\b|[.](?:remove|unlink|rmdir|rmtree|rename|kill|system|Popen|run)\('
    say('tool',a,sha(a.read_bytes()),'lexical command hits',[n for n,x in enumerate(a.read_text('utf8').splitlines(),1) if re.search(pat,x)])
say('Manual operations not in scripts: add new file, Get-FileHash, Set-Location, Get-Content, Python -IB, run saved display. No destructive actions. Initial output, diagnosis and one display diff per a06display_diagnostic.txt and a06display_r2.ps1.')
ck('after',sha(src.read_bytes()),sys.argv[1])
