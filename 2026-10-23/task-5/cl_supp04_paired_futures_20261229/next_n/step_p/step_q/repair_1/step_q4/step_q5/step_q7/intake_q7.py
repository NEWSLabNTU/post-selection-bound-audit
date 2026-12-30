"""A04 only, Q7. No reader or data operations."""
from pathlib import Path
from itertools import islice
import hashlib,sys,datetime,json,csv
sys.stdout.reconfigure(encoding='utf8')
root=Path(__file__).resolve().parent
t5=root.parents[7]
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
    for i in (1,6,8,14,19,31,33,35,37,39,41):
        p,r=files[i],files[i+1]
        check('present '+r.name,r.is_file(),True)
        lines=read(r).splitlines()
        check(r.name,lines[-1],'RESULT: PASS')
        check(p.name,lines[1],'draft sha256 after fill: '+sha(p))
    for i,p,h in sources():check(str(i)+' '+p.name,sha(p),h)
    for j,ns in ((1,range(3,11)),(8,range(11,43)),(31,(43,)),(35,(44,))):
        for n in ns:check(f'{j} binds {n}',sha(files[n]) in read(files[j]),True)
    for line in read(files[4]).splitlines():
        name,h=line.split()
        check(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
    check('gate',sha(t5/'cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    src=Path(sys.argv[1])
    check('own session',src.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
    with src.open('rb') as f:event=json.loads(next(islice(f,2610,2611)))
    msg=event['payload']['output']
    print('authority',2611,event['timestamp'])
    for v in ('<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>',
              '按最新八项缺件补足能接的实际调用',sha(files[1]),sha(files[2])):
        check(v,msg.count(v),1)
    check('item 3',read(files[1]).count('三、A04 独立岗'),1)
    cells=[(v['domain'],v['model']) for v in csv.DictReader(read(files[10]).splitlines(),delimiter='\t')]
    check('latest matrix, independent cells',(len(cells),len(set(cells))),(8,8))
    for n in (13,18):check('prior return '+str(n),read(files[n]).splitlines()[-1],'RESULT: PASS')
    for i,v in [(11,'def summarize('),(11,'def convert_b('),(16,'def receive('),(16,'def mtr('),
                (43,'class Intake:'),(43,'inputs: object'),(44,'class Batch:'),(44,'def inputs(self)')]:
        check('binding '+str(i)+' '+v,v in read(files[i]),True)
    print('RESULT: PASS')
