from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='PREP_CARDS_AND_NONLABEL_ID_20261227'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
def snapshot():
    if not session.is_file():
        say('session source observed unavailable expected own record for evidence',session)
        return
    with session.open('rb') as h:
        lim=h.seek(0,2);h.seek(0)
        say('own record',session, 'snapshot bytes',lim)
        for i,b in enumerate(h,1):
            if h.tell()>lim or not b.endswith(b'\n'):break
            yield i,b
from datetime import datetime,timezone,timedelta
say('PC time',datetime.now(timezone(timedelta(hours=8))).isoformat())
ck('operator',os.environ.get('CODEX_THREAD_ID'),sid)
raw=(rec/'r2_one139.txt').read_bytes()
ck('preserved PC trace',sha(raw),'3a1df76c4b91598176493d4b6396d775869ffaed40292a7180e8416caa620e24')
h=raw.decode('utf-8-sig').splitlines()
w=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
tag='card27_139_ro_1227'
obs={}
for ext in ['cmd','input.sha256','out','err','status']:
    path=w/(tag+'.'+ext)
    ck(str(path),path.is_file(),True)
    b=path.read_bytes();obs[ext]=b
    ck(ext+' original vs PC saved digest',[sha(b)],[l.split()[1] for l in h if l.startswith(ext+' ')])
    say('L range',ext,1 if b else 0,len(b.splitlines()),'size',len(b))
candidate=(home/'CARD27_139_RO.txt').read_bytes()
ck('pinned C2120',sha(candidate),'c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa')
ck('pinned C2121',sha((w/'contact08.py').read_bytes()),'7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33')
ck('actual SSH command byte-for-byte',obs['cmd']==candidate,True)
ck('bytes',len(obs['cmd']),757)
ck('stdin hash record',obs['input.sha256'].decode('ascii'),sha(b''))
ck('stderr bytes',len(obs['err']),0)
times=json.loads(obs['status'])
ck('status shape',len(times),3)
ck('original status captured by caller',[l for l in h if l.startswith('original status ')],['original status '+obs['status'].decode('utf8')])
start,end,rc=times
st=datetime.fromisoformat(start);et=datetime.fromisoformat(end)
say('receipt time',start,end,(et-st).total_seconds(),'s')
ck('start <= end',st<=et,True)
ck('both PC offsets',[st.utcoffset(),et.utcoffset()],[timedelta(hours=8)]*2)
ck('SSH rc',rc,0)
ck('caller rc row',[l for l in h if re.match(r'^rc -?\d+ stderr_bytes ',l)],['rc 0 stderr_bytes 0'])
v=obs['out'].decode('utf8').splitlines()
ck('stdout lines',len(v),4)
ck('PC stdout original slice',h[h.index('rc 0 stderr_bytes 0')+1:h.index('rc 0 stderr_bytes 0')+5],v)
gpu=[x.strip() for x in v[0].split(',')]
ck('GPU field count',len(gpu),4)
ck('GPU index',gpu[0],'0')
say('GPU model',gpu[1],'expected reported device name')
ck('name nonempty',bool(gpu[1]),True)
ck('memory and utilization are decimal fields',[x.isdecimal() for x in gpu[2:]],[True,True])
ck('activity percentage valid',0<=int(gpu[3])<=100,True)
say('GPU observed only index model memory_MiB utilization_percent',gpu)
for idx,path in enumerate(['/home/thsxw','/mnt/wd/thsxw','/var/tmp'],1):
    x=v[idx].split()
    ck(path+' bytes/inodes format',[k.isdecimal() for k in x],[True,True])
    say('stdout',idx+1,path,'observed bytes and inodes',*x,'expected raw counts only, no size threshold or addition')
outer=[]
for i,b in snapshot():
    if i<34176:continue
    if b'"response_item"' not in b[:125] or b'"custom_tool_call_output"' not in b[:190]:continue
    a=json.loads(b)['payload'].get('output')
    if '41f37f' in str(a) and 'stderr_bytes 0' in str(a):
        say('original tool envelope',i,repr(a)[:225])
        outer.append(i)
say('wrapper shell receipt rows',outer,'expected attached external return evidence, compare with real tool exit')
ck('after',sha(src.read_bytes()),sys.argv[1])
