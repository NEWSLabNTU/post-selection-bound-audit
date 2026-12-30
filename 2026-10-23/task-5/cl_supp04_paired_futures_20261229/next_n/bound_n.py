"""29N item 3 only. Local file bindings for the one authorized constructed case."""
import hashlib,sys,json
from pathlib import Path
from itertools import islice
sys.stdout.reconfigure(encoding='utf-8')
here=Path(__file__).resolve().parent
work=here.parent
t5=work.parent
rec=here/'records'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(item,a,b):
    print(item,'observed',a,'expected',b,flush=True)
    if a!=b:raise AssertionError(item)
def verify():
    files={}
    for i,line in enumerate((rec/'sources.txt').read_text('utf8').splitlines(),1):
        path,h=line.split()
        f=(t5 if path.startswith('cl_') or path=='cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md' else work)/path
        files[i]=f
        check(path,sha(f),h)
    for a,r in [(1,2),(3,4),(6,7)]:
        receipt=files[r].read_text('utf8').splitlines()
        check(files[r].name+' result',receipt[-1],'RESULT: PASS')
        check('filled',receipt[1],'draft sha256 after fill: '+sha(files[a]))
    signed=files[1].read_text('utf8').splitlines()
    check('order count',sum(x.startswith('3. 补充 04 ') for x in signed),1)
    check('only case two','只复验 50②' in signed[6],True)
    for c,i in [('C27',9),('C1800',10),('C5595',6),('C5596',7),('C6134',3),('C6135',4),('C6136',5)]:
        target=[x.split(' | ') for x in signed if x.startswith(c+' | sha | ')]
        check('unique '+c,len(target),1)
        check(c+' file',t5/target[0][2][3:],files[i])
        check(c+' sha',target[0][3],sha(files[i]))
    check('authorized note',sha(files[3]) in files[5].read_text('utf8'),True)
    for row in files[9].read_text('utf8').splitlines():
        name,h=row.split()
        check(name,sha(Path('C:/Users/12254/.codex/skills')/name/'SKILL.md'),h)
    check('original failure preserved','0.0082' in files[12].read_text('utf8'),True)
    check('previous hold','0.0082 versus 0.0913' in files[6].read_text('utf8'),True)
    check('signed condition','形状 +0.0913 [C75]' in files[8].read_text('utf8').splitlines()[244],True)
    check('gate',sha(t5/'cl958_reviewer_tools_v6/r3/gate_all.py'),'9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6')
    print('29N 3 and 07 verified',sha(Path(__file__)))
    return files
if __name__=='__main__':
    files=verify()
    session=Path(sys.argv[1])
    check('own thread',session.name,'rollout-2026-12-29T10-39-52-01a2bfab-1fae-7852-aa0e-9118b18f0710.jsonl')
    with session.open('rb') as fp:item=json.loads(next(islice(fp,1393,1394)))
    msg=item['payload']['output']
    print('authority source',session,1394,item['timestamp'])
    for k in ('<source_thread_id>01a278fd-4f4d-72d1-9018-7cd1f5bd5826</source_thread_id>','只做 50② 造数复验',sha(files[1]),sha(files[2])):
        check(k,msg.count(k),1)
    with (rec/'authority.txt').open('x',encoding='utf8',newline='\n') as f:f.write(msg)
    check('previous result in new directory',list(rec.glob('result*')),[])
    for pos,line in enumerate(files[3].read_text('utf8').splitlines()[6:32],7):print('note',pos,line)
    print('intake complete')
