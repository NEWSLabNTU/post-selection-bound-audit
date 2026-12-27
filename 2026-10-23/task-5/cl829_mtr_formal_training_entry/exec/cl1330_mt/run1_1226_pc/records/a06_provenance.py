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
say('Codex 01a2747b-2e5c-7e52-aacc-9b289c34a491, DISPATCH_MTR_WOMD_AFTER06_20261226 only. Source: this session including time handback from 01a278fd-4f4d-72d1-9018-7cd1f5bd5826. Direct command scan with explicit script, SSH and local manual inventory. No prohibited pagination helper; not a full export of the session or internals of dependencies.')
say('Claim numbers 1 dispatch and 06 precondition, 2 resources, shards and common start, 3 unique launch and 07, 4 continuation and 08, 5 joint administrative receipt, 6 post-joint paper scope. All timestamps local UTC+08.')
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_AFTER06_20261226.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
say('premise 1',f,c)
ck('claims',sha(c.read_bytes()),'687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9')
ck('dispatch',sha(f.read_bytes()),'106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff')
bind={}
for line in f.read_text('utf8').splitlines():
    a=line.split(' | ')
    if len(a)!=4 or a[1] not in ('sha','exec'):continue
    k=a[0]
    bind[k]=(root/a[2][3:],a[3])
    role='background (binding index as checked at step 0)'
    for label,nums in [('premise 1','01 02 08 16 17 18 19 20 27 41 49 63 64 81 82 83 84 85 86 87 88 92 94 95 96 100 101 102 103 104 105 106 107 108 109 122 123 124'),('premise 2','03 04 39 40 59 120 121'),('premise 3','69 112 114'),('premise 3/4/5','29 31 32 33 74 110 111'),('premise 4','113 115'),('premise 5','116 117 118 119'),('tool','12 67')]:
        if k[1:] in nums.split():role=label
    say(role,k,*bind[k])
ck('bindings per a06bind.txt',len(bind),89)
say('background: research-core/SKILL.md, research-analysis/SKILL.md. C30 not used to answer, C68 not issued. No new test cases; applicable plan C63 R1.P4 P8 P9, prior cases C46-47 C82-87 C94-96 per order L16. Permission and oversight C16 C74.')
say('Manual inventory: apply_patch Add File PC tools only, Get-FileHash, Get-Content, Show-Numbered, Where-Object, ForEach-Object, Select-Object, Format-List, Set-Location, Resolve-Path, python -IB, write_stdin to collect same process, Out-File -NoClobber compare12718.txt; .NET FileMode.Open/FileShare.None with length and hash guard, EOF append UTF8+LF. Original display failure and narrow correction in a06display_diagnostic.txt/a06display_r2.ps1; a06step0.py ran once. PC source s06end_readback.py tail used as a format reference only. Individual local request paths and hashes recorded below.')
say('premise 2/3/4 cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md existing L160 common start and L161 end 06, append end 07 and 08. Unrelated content not used. Preimage guards and post-readback below. Approved programs read their registered dependencies; no manual access to research materials or any action on another job. No supplementary reading.')
rx=re.compile(r'(?i)\b(?:remove-item|move-item|rm|rmdir|del|erase|unlink|rmtree|truncate|kill|pkill|killall|chmod|chown|sudo|scp|rsync|push)\b|(?:^|\s)(?:>>?|2>)')
def scan(p):
    h=p.read_bytes()
    matches=[(i,x.strip()) for i,x in enumerate(h.decode('utf-8-sig').splitlines(),1) if rx.search(x)]
    say('raw scan',p,sha(h),matches)
def file(p,role):
    data=p.read_bytes()
    say(role,p,'lines 1..'+str(len(data.splitlines())) if data else 'empty',sha(data))
for k in ('C04','C12','C67'):scan(bind[k][0])

for k,role in [('a06step0','1'),('a06display_diagnostic','tool'),('a06display_r2','tool'),('a06bind','1'),('a06ready','2'),('a06guard','2'),('a06end07','3'),('a06end07_readback','3'),('a06end08','4'),('a06end08_readback','4'),('a06paper','6')]:
    p=rec/(k+('.ps1' if k=='a06display_r2' else '.py'))
    scan(p)
    file(rec/(k+'.txt'),'premise '+role if role!='tool' else role)
scan(src)
say('output',out.name)
file(rec/'compare12718.txt','premise 2')
for s in ('20261007','20261008'):file(rec/('a06end_'+s+'_fields.json'),'administrative plan only')
folder=root/'cl131_post_seed2_tools/phase_b/ssh_log'
past=None
watch=[('C111','%04d'%i) for i in range(1,9)]
schedule=[('C59',None),('C03','0003'),('C69','once'),('C112','0001')]+watch+[('C113','0001'),('C114','0001')]+[('C111','%04d'%i) for i in range(9,15)]
schedule+=[('C111','0015'),('C111','0016'),('C115','0001'),('C110','0001'),('C111','0017')]
for n,(key,tag) in enumerate(schedule,12717):
    p,pin=bind[key]
    role='premise '+('2' if n<12719 else '3' if n<12728 else '3/4' if n<12731 else '4/5')
    q=folder/(str(n)+'_10.4.42.241')
    m=json.loads((q/'meta.json').read_bytes())
    say(n,key,p.name,tag,m)
    ck('identity',(m['n'],m['host'],m['rc'],m['request_sha256'],m['stderr_sha256']),(n,'10.4.42.241',0,pin,sha(b'')))
    start,end=[dt.fromisoformat(m[t]) for t in ('start','end')]
    ck('chronology',(past is None or past<=start) and start<=end,True)
    if past and n>=12720:
        say('operator gap',n,(start-past).total_seconds())
        if key in ('C110','C111'):ck('observation within 30min',(end-past).total_seconds()<=1800,True)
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

    if key in ('C111','C110'):
        s=(q/'stdout.txt').read_text('utf8')
        say('watch',n,'server',s.splitlines()[1], 'admin notices',[l.split(' <- ')[0] for l in s.splitlines() if 'TELL THE OWNER' in l or l.startswith('HOLD ')])
        for l in s.splitlines():
            if l.startswith(('step 2026100','step joint','joint step:','the parent:','no step is running','seed 20261007: label opened','seed 20261008: label opened','seed 20261007: EXIT','seed 20261008: EXIT')):
                say(n,l)

ck('25 requests through #12741',len(schedule),25)
ck('sole after06',schedule.count(('C69','once')),1)
ck('06 restart',any(k=='C68' for k,t in schedule),False)
for n,seed in [(12726,'20261007'),(12735,'20261008')]:
    w=(folder/(str(n)+'_10.4.42.241/stdout.txt')).read_text('utf8')
    ck('main seal evidence '+seed,any(l.startswith('seed '+seed+': label opened ') and 'F_product' in l.split('; sealed: ')[-1].split(', ') for l in w.splitlines()),True)
for n,seed in [(12720,'20261007'),(12729,'20261008')]:
    l=(folder/(str(n)+'_10.4.42.241/stdout.txt')).read_text('utf8').splitlines()[-1]
    say('process identity',n,l)
    ck('core set parent child',l.count('[9, 10, 12, 13, 14, 19, 20, 23]'),2)
    ck('seed id',l.split()[0],seed)
ck('end receipt',sha(s.encode()),'8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7')
for seed in ('20261006','20261007','20261008'):
    ck('handover '+seed,'seed '+seed+': EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes' in s,True)
    ck('no reread '+seed,'seed '+seed+': label files read; asked for again 0 times' in s.splitlines(),True)
    ck('single attempt reported '+seed,len([x for x in s.splitlines() if x.startswith('step '+seed+'_')]),1)
ck('joint exit','step joint_01 ended 2026-12-27T00:20:04+0800 rc 0 after ' in s,True)
ac=[int(x) for x in re.findall(r'^joint step: JOINT_step_01\.json, acceptance (\d+)',s,re.M)]
say('joint acceptance',ac,'expected by C116:51 either 0 complete, 2 held values, or 3 absent certificate for passer; C117:273')
ck('accepted',len(ac)==1 and ac[0] in (0,2,3),True)
ck('nothing running','no step is running' in s.splitlines() and 'the parent: not there' in s.splitlines(),True)
say('Last ADMIN display #12741. Individual HELD entries and parent shell rc not in this display. No inspection of private output, JOINT_step content or additional execution.')
say('premise 6',f.with_name('RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md'),f.with_name('CLAIMS_RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.txt'),'paper scope only; separate review after joint. No research objects examined.')
say('Lexical scans are unfiltered: output redirection, comparison operators, wrapper deny list and comments can match. Scope excludes historical commands and server interpreter internals. Commands limited to original bound programs. No deletion, overwrite of original, other process control, or push.')
ck('after',sha(src.read_bytes()),sys.argv[1])
