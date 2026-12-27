"""Compare already saved stand-in artifacts to the executor's recorded observations.
No imports from stage, execution of launch or log code, or reads of results or labels."""
from pathlib import Path
import hashlib
import json
import re
from datetime import datetime
s=Path(__file__).resolve().parents[1]
f=s/'fetched'
r=s/'records'
def read(p):
    return p.read_text(encoding='utf-8-sig')
def load(p):
    return json.loads(read(p))
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(what,obs,expected):
    print(what,'| expected',expected,'| observed',obs,'|','MATCH' if obs==expected else 'MISMATCH',flush=True)
    if obs!=expected:
        raise SystemExit(1)
def line(txt,n):
    return txt.splitlines()[n-1].strip()
def emitted(txt,n):
    raw=line(txt,n)[5:]
    check('printed digest at '+str(n+1),sha(raw.encode()),line(txt,n+1).split()[-1])
    return json.loads(raw)
print('tool',sha(Path(__file__).read_bytes()))
start=read(r/'P123_REHEARSE.txt')
close=read(r/'P123_CLOSE.txt')
cases=read(r/'P123_CASES.txt')
chain=read(f/'chain.log')
con=read(s/'check/test_shared_log_s05.py')
d=emitted(start,2)
key=line(start,8).split()[-1]
check('PC start readback',key,line(start,3).split()[-1])
rel=load(f/'RELEASE.json')
ev=f/'ev'
run=load(ev/'RUN.json')
ns=load(f/'NOT_STARTED_reh.json')
later=load(f/'NOT_STARTED_after.json')
post=load(ev/'POST_EXIT.json')
server=[json.loads(y) for y in read(f/'ACCESS_LOG_WOMD_MULTI.jsonl').splitlines()]
pid=read(ev/'PID').strip()
check('chain report',post,json.loads('\n'.join(chain.splitlines()[194:255])) if line(chain,255)=='}' else json.JSONDecoder().raw_decode('\n'.join(chain.splitlines()[194:]))[0])
end=emitted(close,18)
other=emitted(close,32)
following=emitted(close,38)
for tag,item in [('release',rel),('run',run),('early',ns['run']),('post',post['run']),('later',later['run']),('server',server[0])]:
    check(tag+' start digest',item['shared_log_start_line_sha256'],key)
    check(tag+' root',item['run_root'],d['run_root'])
    if tag!='release':
        check(tag+' mode',item['mode'],d['mode'])
print('release mode as filed',rel['mode'],'start mode',d['mode'])
check('two end lines reference this start',(end['start_line_sha256'],other['start_line_sha256']),(key,key))
check('pre-write log hashes',[line(close,n).split()[3] for n in (20,34)],[line(start,4).split()[-1]]*2)
check('fork after first end vs second end',(line(close,22),line(close,36),line(close,42)),('WRITTEN',)*3)
check('additional start following the early snapshot',line(close,40).split()[3],line(close,34).split()[-1])
check('additional row kind',following['kind'],'start')
check('stored post report hash',sha((ev/'POST_EXIT.json').read_bytes()),end['report_sha256'])
check('stored early report hash',sha((f/'NOT_STARTED_reh.json').read_bytes()),other['report_sha256'])
check('early hash in chain',line(chain,63).split()[4],other['report_sha256'])
check('release bytes used by post & close',[post['run']['release_sha256'],end['release_sha256']],[sha((f/'RELEASE.json').read_bytes())]*2)
check('recorded count from each distinct source',(post['label_openings'],ns['label_openings']),(end['label_openings'],other['label_openings']))
check('early vs late report result', (ns['label_openings'],later['label_openings']),(0,'未知'))
check('server close count',server[1]['label_openings'],end['label_openings'])
check('server log digest',sha((f/'ACCESS_LOG_WOMD_MULTI.jsonl').read_bytes()),post['3_server_log']['sha256'])
acc=f/'run/ACCESS_20261212.jsonl'
check('stand-in receipt digest',sha(acc.read_bytes()),post['1_access_record']['sha256'])
check('stand-in scan tag',load(acc)['seed'],server[0]['scan_tag'])
check('stand-in provider',load(acc)['source_identity']['provider'],'synthetic')
check('PID in PROCESS, server, exit report, terminal test, SID',(read(ev/'PROCESS.txt').split()[0][4:],str(server[0]['pid']),post['run']['pid'],line(chain,176).split()[-4],line(chain,176).split()[-1]),(pid,)*5)
check('terminal',line(chain,176).split()[-2],'?')
dates=[d['time'],ns['written'],line(chain,154).split()[0],load(acc)['time'],post['written'],later['written'],end['time'],other['time'],following['time']]
print('stored timestamps, in order',*dates)
check('early precedes launch, scan, post and both closes in stored times',all(datetime.fromisoformat(a)<datetime.fromisoformat(b) for a,b in zip(dates,dates[1:])),True)
first=emitted(cases,105)
nextstart=emitted(cases,115)
check('record used in stub case',sha((r/'log_s05/NS.json').read_bytes()),first['report_sha256'])
print('stub proof keys',list(load(r/'log_s05/NS.json')['items']))
print('case record count and next kind',first['label_openings'],nextstart['kind'])
print('first recorded plan',line(read(r/'PLAN_SHA.txt'),1),'first local case',json.loads(line(cases,7)[5:])['time'],'chain start',line(chain,1).split()[0])
for p in (f/'NOT_STARTED_reh.json',f/'NOT_STARTED_after.json',f/'RELEASE.json',ev/'POST_EXIT.json',f/'ACCESS_LOG_WOMD_MULTI.jsonl',acc,f/'run/EVENTS.jsonl',ev/'RUN.json',ev/'PROCESS.txt',f/'t_stop/POST_EXIT.json',f/'t_stop2/POST_EXIT.json',r/'log_s05/NS.json',s.parent/'REPORT_CL1164_LAUNCHER_R3.md',s/'check/test_shared_log_s05.py',s/'check/check_s05.py',r/'DIFF_make_release.py__make_release_rehearsal.py.txt'):
    print('input',p.relative_to(s.parent),sha(p.read_bytes()))
print('RESULT: PASS')
