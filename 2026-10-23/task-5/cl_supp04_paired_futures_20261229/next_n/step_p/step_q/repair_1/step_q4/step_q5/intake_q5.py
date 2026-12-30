"""Local item 3 authority and eight-cell incremental scope."""
from pathlib import Path
from itertools import islice
import hashlib,sys,datetime,re,json
sys.stdout.reconfigure(encoding='utf8')
root=Path(__file__).resolve().parent
t5=root.parents[6]
rec=root/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return p.read_text('utf-8-sig')
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
def sources():
    for n,row in enumerate(read(rec/'sources.txt').splitlines(),1):
        f,h=row.split()
        yield n,t5/f,h
if __name__=='__main__':
    print('start',datetime.datetime.now().astimezone().isoformat(),sha(Path(__file__)))
    files={i:p for i,p,h in sources()}
    for i in (1,6,10,27,29,31,33,35,37,39):
        p,r=files[i],files[i+1]
        check('present '+r.name,r.is_file(),True)
        lines=read(r).splitlines()
        check(r.name,lines[-1],'RESULT: PASS')
        check(p.name,lines[1],'draft sha256 after fill: '+sha(p))
    for i,p,h in sources():
        check(str(i)+' '+p.name,sha(p),h)
    for j,ns in ((1,range(3,10)),(6,range(10,29)),(10,range(29,41))):
        for n in ns:check(f'{j} binds {n}',sha(files[n]) in read(files[j]),True)
    for line in read(files[4]).splitlines():
        name,h=line.split()
        check(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
    check('gate',sha(t5/'cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    src=Path(sys.argv[1])
    check('own session',src.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
    with src.open('rb') as f:event=json.loads(next(islice(f,2422,2423)))
    msg=event['payload']['output']
    print('authority',2423,event['timestamp'])
    for v in ('<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>',
              '仅第三项，使用本岗普通旧件，不占主线',sha(files[1]),sha(files[2])):
        check(v,msg.count(v),1)
    check('item 3',read(files[1]).count('三、独立 A04 程序岗'),1)
    check('scope',sum(s.startswith('A04\t') for s in read(files[9]).splitlines()),1)
    check('cells',len(read(files[12]).splitlines())-1,8)
    check('prior report',read(files[15]).splitlines()[-1],'RESULT: PASS')
    check('prior production limitation','real loading and coverage still unverified' in read(files[6]),True)
    check('native fixture limitation','toy:A04:DenseTNT' in read(files[22]),True)
    board=read(files[8])
    for k,v in [('A04','补充 04 独立岗 · 八格原保管岗'),('W04','Wayformer WOMD 241 原岗'),
                ('A08','MTR WOMD 241 原岗'),('N03','Wayformer 开发 142 原岗'),('N07','MTR 118 原岗'),
                ('A19','AutoBot CL436执行原岗'),('A20','NDPNet原写端'),('A22','DenseTNT原保管人'),('N02','CL286 原出具岗、统筹')]:
        rows=re.findall(r'\{"id":"'+k+r'"[^{}]+\}',board)
        check(k+' custodian hint only',[json.loads(line)['w'] for line in rows],[v])
    print('RESULT: PASS')
