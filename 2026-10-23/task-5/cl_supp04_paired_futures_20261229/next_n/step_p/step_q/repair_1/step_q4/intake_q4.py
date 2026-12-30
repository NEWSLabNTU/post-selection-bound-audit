"""A04 item 3, prior evidence and incremental authority only."""
from pathlib import Path
import datetime, hashlib, sys, json
from itertools import islice
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parent
t5=root.parents[5]
rec=root/'records'
session_name='rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl'
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    return p.read_text('utf-8-sig')
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
def sources():
    for i,line in enumerate(read(rec/'sources.txt').splitlines(),1):
        f,h=line.split()
        yield i,t5/f,h
if __name__=='__main__':
    print(datetime.datetime.now().astimezone().isoformat(),'script',sha(Path(__file__)))
    files={i:p for i,p,h in sources()}
    for i in (1,6,9,13,15,17,19,21):
        f,r=files[i],files[i+1]
        check('present '+r.name,r.is_file(),True)
        lines=read(r).splitlines()
        check(r.name,lines[-1],'RESULT: PASS')
        check(f.name,lines[1],'draft sha256 after fill: '+sha(f))
    for i,p,h in sources():
        check(str(i)+' '+p.name,sha(p),h)
    for j,ns in [(1,range(3,19)),(6,range(19,29)),(6,range(32,37)),(19,(29,30)),(21,(31,))]:
        for n in ns:
            check(f'{j} binds {n}',sha(files[n]) in read(files[j]),True)
    for line in read(files[4]).splitlines():
        name,h=line.split()
        check(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
    check('gate',sha(t5/'cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    src=Path(sys.argv[1])
    check('current thread',src.name,session_name)
    with src.open('rb') as f:event=json.loads(next(islice(f,2250,2251)))
    print('authority',2251,event['timestamp'])
    body=event['payload']['output']
    for word in ('<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>',
                 '本机第3项，已有实接不重做，不动主线',sha(files[1]),sha(files[2])):
        check(word,body.count(word),1)
    check('reason',read(files[1]).count('3. 补充四独立岗'),1)
    check('prior format-only scope','constructed aggregate examples' in read(files[6]),True)
    check('prior wire construction','sample.w29(s,base,inc)' in read(files[34]),True)
    check('original accepted output',read(files[35]).splitlines()[-1],'RESULT: PASS')
    check('matrix rows',len(read(files[8]).splitlines())-1,8)
    check('WOMD increment entries',sum('29L' in x for x in read(files[8]).splitlines()),2)
    check('prior registry',len(read(files[36]).splitlines())-1,876)
    print('RESULT: PASS')
