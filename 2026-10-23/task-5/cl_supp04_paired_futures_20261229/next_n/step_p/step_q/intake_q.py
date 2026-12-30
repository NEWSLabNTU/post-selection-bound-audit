"""29Q step 0, ordinary administrative evidence and interface sources only."""
import datetime, hashlib, sys, json, difflib
from pathlib import Path
from itertools import islice

root = Path(__file__).resolve().parent
rec = root/'records'
work = root.parents[2]
t5 = work.parent
session_name = 'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl'
sys.stdout.reconfigure(encoding='utf-8')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,x,y):
    print(k, 'observed', x, 'expected', y, flush=True)
    if x != y: raise SystemExit(1)
def sources():
    for i,r in enumerate((rec/'sources.txt').read_text('utf8').splitlines(),1):
        file,h=r.split()
        yield i,t5/file,h
def text(p):
    return p.read_text('utf-8-sig')
def verify():
    files={i:p for i,p,h in sources()}
    for i in (1,*range(7,30,2)):
        p,r=files[i],files[i+1]
        check('present '+r.name,r.is_file(),True)
        lines=text(r).splitlines()
        check(r.name,lines[-1],'RESULT: PASS')
        check(p.name,lines[1],'draft sha256 after fill: '+sha(p))
    for i,p,h in sources():
        check(str(i)+' '+p.name,sha(p),h)
    for j,ns in [(1,range(3,13)),(7,(13,15,17,19)),(19,(31,32,33,34)),(21,(35,)),(23,(36,)),(11,(37,))]:
        for n in ns:
            check(f'parent {j} contains digest {n}',sha(files[n]) in text(files[j]),True)
    for name,h in (r.split() for r in text(files[4]).splitlines() if r.strip()):
        check(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
    for name,h in [('gate_all','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),('commit_gate','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
        check(name,sha(t5/'cl958_reviewer_tools_v6/r3'/(name+'.py')),h)
    check('A04 queue rows',sum(r.startswith('A04\t') for r in text(files[6]).splitlines()),1)
    check('assigned line',text(files[1]).count('3. A04。补充 04 独立岗'),1)
if __name__=='__main__':
    print('local',datetime.datetime.now().astimezone().isoformat(),sha(Path(__file__)),sha(rec/'sources.txt'))
    verify()
    src=Path(sys.argv[1])
    check('source',src.name,session_name)
    with src.open('rb') as f:
        rows={i:json.loads(line)['payload'] for i,line in enumerate(islice(f,1816,1857),1817) if i in (1817,1851,1853,1857)}
    msg=rows[1817]['output']
    for s in ['<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>','第三项 A04 仅共用汇总接口和未覆盖列']+[h for i,p,h in sources() if i<=2]:
        check(s,msg.count(s),1)
    print('Raw tooling diagnostic, local session 1851/1853/1857. JS string construction before command launch.')
    old,new=rows[1851]['input'],rows[1857]['input']
    print(old)
    for line in rows[1853]['output']: print(line['text'])
    print(new)
    print(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'prefix-first','prefix-fixed')))
    print('RESULT: PASS')
