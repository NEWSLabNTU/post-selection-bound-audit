"""Only the second assignment and its common authority. No access to item 1."""
import sys,hashlib,datetime,json
from itertools import islice
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
root=Path(__file__).resolve().parent
rec=root/'records'
work=root.parent.parent
t5=work.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise AssertionError(k)
def inputs():
    for i,line in enumerate((rec/'bindings.txt').read_text('utf8').splitlines(),1):
        f,h=line.split()
        yield i,t5/f,h
def verify():
    files={}
    for i,p,h in inputs():
        check(i,sha(p),h)
        files[i]=p
    for i in [1,6,9,11,13]:
        r=files[i+1].read_text('utf8').splitlines()
        check('adjacent '+str(i),files[i+1].name,'CLAIMS_'+files[i].stem+'.txt')
        check('result '+str(i),r[-1],'RESULT: PASS')
        check('filled '+str(i),r[1],'draft sha256 after fill: '+sha(files[i]))
    order=files[1].read_text('utf8').splitlines()
    check('item 2',sum(s.startswith('2. 补充 04 独立岗。') for s in order),1)
    for i,cid in enumerate([7012,7013,7014,7024,7042,7011,7010,7035,7009,7034,7006,7031],3):
        fields=[r.split(' | ') for r in order if r.startswith(f'C{cid} | sha | ')]
        check('unique '+str(cid),len(fields),1)
        check('file '+str(cid),t5/fields[0][2][3:],files[i])
        check('sha '+str(cid),fields[0][3],sha(files[i]))
    for l in files[4].read_text('utf8').splitlines():
        name,h=l.split()
        check(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
    for name,h in [('gate_all','9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6'),('commit_gate','784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb'),('review_rules','1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505')]:
        check(name,sha(t5/'cl958_reviewer_tools_v6/r3'/(name+'.py')),h)
    cov=files[25].read_text('utf8').splitlines()
    check('earlier Q0-only seed blocks',sum('Q0 folds 5 Q1 folds 0 Q1 checked windows 0' in s for s in cov),12)
    check('previous skew seed blocks',sum(s.startswith('45 skew ') for s in cov),0)
    check('old failure retained','0.0082' in files[26].read_text('utf8'),True)
    check('old fixed scope','fixed parameters' in files[11].read_text('utf8'),True)
    check('later recheck scope','+0.09129347163644576' in files[13].read_text('utf8'),True)
if __name__=='__main__':
    print('intake',datetime.datetime.now().astimezone().isoformat(),sha(Path(__file__)))
    verify()
    src=Path(sys.argv[1])
    check('own thread',src.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
    with src.open('rb') as f:item=json.loads(next(islice(f,1583,1584)))
    msg=item['payload']['output']
    print('source',src,1584,item['timestamp'])
    for s in ['<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>','偏斜小例只查实际选择分支']+[h for i,p,h in inputs() if i<3]:
        check(s,msg.count(s),1)
    check('prior runs in step_p',list(rec.glob('start*')),[])
    with (rec/'authority.txt').open('x',encoding='utf8',newline='\n') as f:f.write(msg)
    print('29P item 2 verified')
