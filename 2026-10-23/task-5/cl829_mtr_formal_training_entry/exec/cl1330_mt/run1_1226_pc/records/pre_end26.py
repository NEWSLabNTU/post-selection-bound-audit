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

import ast, datetime
from datetime import datetime as DT
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
dis=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_WOMD_241_PRELABEL_20261226.md'
say('Scope 01a2747b-2e5c-7e52-aacc-9b289c34a491 PRELABEL only. No paging. Original operator tool history manually transcribed, plus direct scan of the 15 request files and bound local helpers. Not a full automated history scan.')
say('1 mandate and installation  2 resources and baseline  3 check and startup  4 observation  5 three child exits and receipt')
say('premise 1',dis,dis.with_name("CLAIMS_"+dis.stem+".txt"))
bindings={}
for l in (rec/'prelabel0.txt').read_text(encoding='utf8').splitlines():
    z=l.split(' | ')
    if len(z)!=4 or z[1] not in ('sha','exec'):continue
    k=z[0].split()[-1]
    bindings[k]=z[2]
    role='background'
    for why,group in [('premise 1','16 17 20 21 22 23 24 25 26 28 33 35 36 37 38 41 46 47 63 64 81 82 83 84 85 86 87 92 94 95 96'),('premise 2','01 03 04 59'),('premise 3','05 06 07 09 31 32'),('premise 4','11 29 74'),('premise 5','10 34 51 52 53 65'),('tool 2-5','12 67')]:
        if k[1:] in group.split():role=why
    say(role,k,z[2],z[3])
ck('registered',len(bindings),62)
say('manual PC: Get-Date, Get-Content, Select-Object, Select-String, ForEach-Object formatting, Get-FileHash, Resolve-Path, Set-Location, apply_patch Add File, python -IB, Out-File -NoClobber records/base12691.txt, clock.sleep. No destructive shell action observed. No re-use of paging helper. No running the 06/all commands.')
say('manual additional sources: bound skill guidance research-core/research-analysis (background); dispatch and its claims (1); individual local start/check/watch/receipt code (3-5); bound programs read their registered dependencies as designed, no independent traversal. Wrapper ancillary bookkeeping not scanned.')
rx=re.compile(r'(?i)\b(?:remove-item|move-item|rm|rmdir|del|erase|unlink|rmtree|truncate|kill|pkill|killall|chmod|chown|sudo|scp|rsync|push)\b|(?:^|\s)(?:>>?|2>)')
def scan(p,b):
    hits=[(i,x.strip()) for i,x in enumerate(b.decode('utf-8-sig').splitlines(),1) if rx.search(x)]
    say('scan raw matching lines',p,hits)
for file in [rec/(k+'.py') for k in ('prelabel0','pre_bind','pre_admin','pre_start_audit','pre_end26')]+[home/'compare_shards.py',home/'carrier26_r2.py']:
    data=file.read_bytes()
    say('tool',file,sha(data))
    scan(file,data)
for part in ('prelabel0','pre_bind','pre_admin','pre_start_audit','base12691'):
    p=rec/(part+'.txt')
    say('premise 1-4',p,sha(p.read_bytes()))
say('tool output',out.name)
start=None
for n,code in enumerate(['59','03','05','06','07','09']+['11']*8+['10'],12690):
    d=folder/(str(n)+'_10.4.42.241')
    p=root/bindings['C'+code][3:]
    m=json.loads((d/'meta.json').read_bytes())
    say('premise',2 if n<=12691 else 3 if n<=12695 else 4 if n<=12702 else 5,'C'+code,m)
    ck('host,id,rc',(m['host'],m['n'],m['rc']),('10.4.42.241',n,0))
    if code!='59':
        label='once' if code in ('05','07') else '%04d'%(n-12695 if code=='11' else 1)
        wire=rec/('wire_'+p.name+'_'+label+'.txt')
        say('tool log',wire,sha(wire.read_bytes()))
    for k in ('meta','request','stdout','stderr'):
        q=d/(k+('.json' if k=='meta' else '.txt'))
        b=q.read_bytes()
        say('premise',q,'lines 1..'+str(len(b.splitlines())) if b else 'empty',sha(b))
        if k=='meta': continue
        if k=='request':
            say('request CRLF count',b.count(b'\r\n'))
            b=b.replace(b'\r\n',b'\n')
            ck(p.name,b==p.read_bytes(),True)
            scan(q,b)
        if k=='stderr':ck('stderr bytes',len(b),0)
        if k=='stdout':s=b.decode('utf8')
        ck(k,sha(b),m[k+'_sha256'])
    if code=='11':
        now=DT.fromisoformat(m['end'])
        if start is not None:
            gap=(now-start).total_seconds()
            ck('watch spacing '+str(gap)+' s within 1800',0<gap<=1800,True)
        start=now
        if n<12703:
            ck('running children',s.count('no EXIT; its process: there'),3)
            ck('parent','the parent: there' in s,True)
        else:
            say(s)
            ck('ended',re.findall(r'step prelabel_(\d+)_01 ended \S+ rc 0 after',s),['20261006','20261007','20261008'])
            ck('parent exited','the parent: not there' in s,True)
    if code=='10':
        l=s.splitlines()[1]
        prefix='PRELABEL receipt hashes and comparison maxima only '
        ck('scope',l.startswith(prefix),True)
        x=ast.literal_eval(l[len(prefix):])
        ck('seeds',sorted(x),[20261006,20261007,20261008])
        for key,(pin,(a,b,passed)) in sorted(x.items()):
            say(key,pin,'six fields',a,'<=1e-9','feature',b,'<=1e-12')
            ck('format/limits/accepted',(bool(re.fullmatch('[0-9a-f]{64}',pin)),0<=a<=1e-9,0<=b<=1e-12,passed),(True,True,True,True))
say('Scan interpretation: the scanner regex itself, comparison operators, /dev/null, tmux pipeline/log append and start commands are inspected manually. Not a recursive scan of remote Python dependencies. No separate truth access or in-place change. No missing required receipt. P06 and all out of scope.')
ck('after',sha(src.read_bytes()),sys.argv[1])
