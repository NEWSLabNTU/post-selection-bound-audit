"""Administrative evidence on the PC only. No station or research payload."""
from pathlib import Path
from datetime import datetime
import hashlib, ast, json, re,sys
base=Path(__file__).resolve().parent
t=base.parents[1]
r=t/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc\records'
def sha(x):return hashlib.sha256(x).hexdigest()
def check(key,x,y):
    print(key,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(key)
def get(path,want):
    buf=path.read_bytes()
    check(str(path.relative_to(t)),sha(buf),want)
    return buf
check('audit pre',sha(Path(__file__).read_bytes()),sys.argv[1])
order=base/'DISPATCH_MTR_WOMD_AFTER06_20261226.md'
digest='106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff'
c=get(base/('CLAIMS_'+order.stem+'.txt'),'687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9').decode().splitlines()
check('step zero',('draft sha256 after fill: '+digest in c,c[-1]),(True,'RESULT: PASS'))
pins={}
for line in get(order,digest).decode().splitlines():
    if ' | sha | ' in line or ' | exec | ' in line:
        k,_,p,h=line.split(' | ')
        pins[k]=(t/p[3:],h)
        get(*pins[k])
check('order bindings',len(pins),89)
ev=get(r/'a06_provenance.txt','ec8044879a5d7c18ba3765a57ce8bf63fbb6c8289a2d328d459c7c86ce819125').decode().splitlines()
get(r/'a06_provenance.py','39bb1159d42fa5f9f0ec2d8b406427388c0048e62d09f976f70d2c4d9cbc9727')
check('provenance tail',ev[-1],'after observed 39bb1159d42fa5f9f0ec2d8b406427388c0048e62d09f976f70d2c4d9cbc9727 expected 39bb1159d42fa5f9f0ec2d8b406427388c0048e62d09f976f70d2c4d9cbc9727')
local=set()
for l in ev:
    if not l.startswith(('premise ','tool ','administrative plan only ','raw scan ')):continue
    a=re.search(r'(D:\\[^ ]+) (?:lines 1\.\.\d+ )?([a-f0-9]{64})(?: |$)',l)
    if a and Path(a[1]).parent==r:
        get(Path(a[1]),a[2])
        local.add(Path(a[1]).name)
check('required base',sorted(set('a06display_diagnostic.txt a06display_r2.txt a06step0.txt a06bind.txt a06ready.txt a06guard.txt a06paper.txt a06end07_readback.txt a06end08_readback.txt compare12718.txt'.split())-local),[])
check('display only',(r/'a06step0.txt').read_bytes()==(r/'a06display_r2.txt').read_bytes(),True)
schedule=['C59','C03','C69','C112']+['C111']*8+['C113','C114']+['C111']*8+['C115','C110','C111']
raw={}
last=None
times={}
for n,k in enumerate(schedule,12717):
    p=t/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')
    row=[l for l in ev if l.startswith(str(n)+' '+k+' ')]
    check('issue count '+str(n),len(row),1)
    m=json.loads((p/'meta.json').read_bytes())
    check('meta '+str(n),m,ast.literal_eval(row[0][row[0].index('{'):]))
    check('binding '+str(n),(m['n'],m['host'],m['rc'],m['request_sha256']),(n,'10.4.42.241',0,pins[k][1]))
    req=(p/'request.txt').read_bytes().replace(b'\r\n',b'\n')
    check('script '+str(n),req==pins[k][0].read_bytes(),True)
    raw[n]=get(p/'stdout.txt',m['stdout_sha256']).decode()
    check('empty stderr '+str(n),get(p/'stderr.txt',m['stderr_sha256']),b'')
    start,end=map(datetime.fromisoformat,[m['start'],m['end']])
    check('order '+str(n),start<=end and (last is None or last<=start),True)
    if n>12720:
        print('control gap seconds',n,(start-last).total_seconds())
        check('cadence '+str(n),(end-last).total_seconds()<=1800,True)
    if k in ('C110','C111'):
        check('notifications '+str(n),[s for s in raw[n].splitlines() if 'TELL THE OWNER' in s or s.startswith('HOLD ')],[])
    last=end
    times[n]=end
check('total, continuation, restart',(len(raw),schedule.count('C69'),schedule.count('C68')),(25,1,0))
log=t/'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md'
with log.open('rb') as f: ll=[f.readline() for _ in range(163)]
start=json.loads(ll[159])
check('ruling, release, seeds',(start['owner_ruling_sha256'],start['release_sha256'],start['seeds']),(pins['C16'][1],pins['C92'][1],[20261006,20261007,20261008]))
last_frame=raw[12741].splitlines()
for seed,i in [(20261006,161),(20261007,162),(20261008,163)]:
    row=json.loads(ll[i-1])
    check('end line '+str(i),(row['kind'],row['seed'],row['release_sha256'],row['start_line_sha256'],row['exit_code'],row['label_openings'],row['read_again']),('end',seed,pins['C92'][1],sha(ll[159].rstrip(b'\r\n')),0,1,0))
    tag='seed %s: '%seed
    check('handoff '+str(seed),any(s.startswith(tag+'EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes') for s in last_frame),True)
    check('no reread '+str(seed),tag+'label files read; asked for again 0 times' in last_frame,True)
    check('one run '+str(seed),[s.split()[1] for s in last_frame if s.startswith('step %s_'%seed)],[str(seed)+'_01'])
    opened,=[s for s in last_frame if s.startswith(tag+'label opened ')]
    check('secondary records '+str(seed),set(('F_product','F_statistics','F_acted','F_decision','F_gain','F_pick'))<=set(opened.split('sealed: ')[1].split(', ')),True)
    print('time',opened.split(';')[0])
    if i==161:continue
    plan=json.loads((r/('a06end_%d_fields.json'%seed)).read_bytes())
    check('guard '+str(i),(sha(b''.join(ll[:i-1])),len(b''.join(ll[:i-1])),i),(plan['sha256'],plan['length'],plan['line_no']))
    check('appended '+str(i),row,plan['row'])
    active,watch,close,seal=(12720,12728,12730,12726) if i==162 else (12729,12738,12739,12735)
    state=raw[active].splitlines()[-1]
    check('cpu and seed '+str(active),(state.split()[0],state.count('[9, 10, 12, 13, 14, 19, 20, 23]')),(str(seed),2))
    x=json.loads(raw[close].splitlines()[-1])
    check('exit id '+str(seed),(x['seed'],x['access'],x['handed'],x['points'],x['opened'],x['release'],x['exit_rc'],x['read_again'],x['at']),(str(seed),row['access_record_sha256'],row['handed_sha256'],[True]*4,True,row['release_sha256'],0,0,row['ended_at']))
    check('admin time '+str(seed),datetime.fromisoformat(row['time'])>=times[close],True)
    check('observed end '+str(seed),'step %s_01 ended %s rc 0 '%(seed,x['at']) in raw[watch],True)
    found=[n for n,w in raw.items() if any(s.startswith(tag+'label opened ') and 'F_product' in s.split(' <- ')[0].split('; sealed: ')[-1].split(', ') for s in w.splitlines())]
    check('first sealed witness '+str(seed),found[0],seal)
    print('first seen',seed,found[0],raw[found[0]].splitlines()[1])
check('joint count',[s.split()[1] for s in last_frame if s.startswith('step joint_')],['joint_01'])
check('joint rc',any(s.startswith('step joint_01 ended ') and ' rc 0 ' in s for s in last_frame),True)
check('joint official codes',[s for s in last_frame if s.startswith('joint step:')],['joint step: JOINT_step_01.json, acceptance 2'])
check('released admin',('no step is running' in last_frame,'the parent: not there' in last_frame),(True,True))
print('admin-only, no interpretation of hidden fields, request files',len(raw),'dispatch',len(pins),'original PC files',len(local))
check('audit post',sha(Path(__file__).read_bytes()),sys.argv[1])
