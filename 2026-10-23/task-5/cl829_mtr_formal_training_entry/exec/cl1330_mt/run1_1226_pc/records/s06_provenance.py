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

from datetime import datetime as dt
say('Source Codex 01a2747b-2e5c-7e52-aacc-9b289c34a491, DISPATCH_MTR_WOMD_SINGLE06_20261226_r2 only. Current turn tool history transcribed manually; native scan of named requests, carrier, comparator and local checks. No read_thread/pagination. No full transcript or remote-dependency coverage claimed.')
say('1. Mandate, prior installation, PRELABEL and readiness. 2. Resources, comparison, log start. 3. Single start, watch and seal. 4. EXIT, handover, log end.')
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
say('premise 1',f,c)
ck('dispatch',sha(f.read_bytes()),'fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76')
ck('claims',sha(c.read_bytes()),'6d13337edbff15b9c8a6bbc0b1a19bd658226883413f19a45dd87b14e62133f2')
bind={}
for line in f.read_text('utf8').splitlines():
    a=line.split(' | ')
    if len(a)!=4 or a[1] not in ('sha','exec'):continue
    k=a[0]
    bind[k]=(root/a[2][3:],a[3])
    role='background'
    for label,nums in [('premise 1','01 02 08 10 15 16 17 18 19 20 27 34 41 42 43 44 46 47 48 50 54 55 56 57 58 63 64 65 81 82 83 84 85 86 87 88 92 94 95 96'),('premise 2','03 04 39 40 59'),('premise 3','14 31 32 33 51 52 53 68 75'),('premise 3/4','11 29 74'),('premise 4','76'),('tool','12 67')]:
        if k[1:] in nums.split():role=label
    say(role,k,*bind[k])
ck('bound files per s06bind.txt',len(bind),64)
say('background research-core/SKILL.md research-analysis/SKILL.md; this session. C13, C30, C69 only hashed. No answer, restart or all.')
say('manual list of PC file-touching actions: apply_patch exclusive new files in records, Get-FileHash, Get-Date, Get-Content, Select-String, Select-Object, ForEach-Object, Resolve-Path, Set-Location, python -IB, Out-File -NoClobber compare12706.txt; direct .NET FileMode.Open/FileShare.None checked preimage and length and wrote at EOF, UTF8 JSON with LF, logged L160 and L161. No deletion, move, overwrite or push. No other user process queried manually.')
say('premise 2/4 cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md (registration identity and conflicts; format L77-78, MTR historical mentions L28,35,36,111; start L160 and end L161 only).')
say('input notes: wrapper bookkeeping per C12, programs read their registered dependencies under the approved access block. No manual research or label retrieval. No paging scanner used, as instructed. No missing required item identified.')
rx=re.compile(r'(?i)\b(?:remove-item|move-item|rm|rmdir|del|erase|unlink|rmtree|truncate|kill|pkill|killall|chmod|chown|sudo|scp|rsync|push)\b|(?:^|\s)(?:>>?|2>)')
def scan(p):
    h=p.read_bytes()
    matches=[(i,x.strip()) for i,x in enumerate(h.decode('utf-8-sig').splitlines(),1) if rx.search(x)]
    say('raw scan',p,sha(h),matches)
def file(p,role):
    data=p.read_bytes()
    say(role,p,'lines 1..'+str(len(data.splitlines())) if data else 'empty',sha(data))
for k in ('C04','C12','C67'):scan(bind[k][0])
for k,role in [('s06z','1'),('s06bind','1'),('s06admin','2'),('s06log0','2'),('s06log_fields','2'),('s06log_plan','2'),('s06log_readback','2'),('s06seal','3'),('s06close','4'),('s06end_readback','4')]:
    p=rec/(k+'.py')
    scan(p)
    file(rec/(k+'.txt'),'premise '+role)
scan(src)
say('tool output',out.name)
file(rec/'compare12706.txt','premise 2')
file(rec/'s06end_fields.json','tool 4')
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
past=None
for n,(key,tag) in enumerate([('C59',None),('C03','0002'),('C68','once'),('C75','0001')]+[('C14','%04d'%i) for i in range(1,6)]+[('C11','0009'),('C76','0001')],12705):
    p,pin=bind[key]
    role='premise '+('2' if n<12707 else '3' if n<12714 else '4')
    q=folder/(str(n)+'_10.4.42.241')
    m=json.loads((q/'meta.json').read_bytes())
    say(n,key,p.name,tag,m)
    ck('identity',(m['n'],m['host'],m['rc'],m['request_sha256'],m['stderr_sha256']),(n,'10.4.42.241',0,pin,sha(b'')))
    start,end=[dt.fromisoformat(m[t]) for t in ('start','end')]
    ck('chronology',(past is None or past<=start) and start<=end,True)
    if past and n>=12708:
        say('operator gap',n,(start-past).total_seconds())
        if n==12714:ck('post-seal next observation within 30min',(end-past).total_seconds()<=1800,True)
    past=end
    for nm in ('request.txt','meta.json','stdout.txt','stderr.txt'):
        t=q/nm
        file(t,role)
        if nm=='meta.json':continue
        h=t.read_bytes()
        if nm=='request.txt':
            say('request CRLF count',h.count(b'\r\n'))
            h=h.replace(b'\r\n',b'\n')
            ck('normalized',h==p.read_bytes(),True)
            scan(t)
        ck(nm,sha(h),m[nm[:-4]+'_sha256'])
    if tag:file(rec/('wire_'+p.name+'_'+tag+'.txt'),'tool')
say('R1.P4/P6/P7/P8/P9 source C63 and user ruling C16. Tests credited as supplied C46-47 C82-87 C94-96. No counterexample run in production.')
say('No start beyond C68. Real metadata only. No right to restart or hand over to 07 acquired through this scan.')
ck('after',sha(src.read_bytes()),sys.argv[1])
