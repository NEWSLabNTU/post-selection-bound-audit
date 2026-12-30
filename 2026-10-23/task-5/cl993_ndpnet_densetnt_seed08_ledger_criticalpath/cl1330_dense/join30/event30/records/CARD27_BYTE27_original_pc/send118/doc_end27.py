"""Administrative receipt parser. Strictly one existing wrapper record in the custodial PC."""
from pathlib import Path
from datetime import datetime
import hashlib,re,traceback
X=Path(__file__).resolve().parent
R=X/'records'
T=Path.cwd()
W=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/tools/n0_118.py'
F=X.parent/'CARD27_fixed_02.sh'
RC=R/'CARD27_118_custody_01.txt'
PIN='a7a4ebcd4675c5dd9db049ed1e945818323a55d2efc27b9aa9ba9a3b95c28cf4'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def check(k,x,y=True):
    print(k,'expected',y,'observed',x,file=log,flush=True)
    if x!=y:raise ValueError(k)
def finish():
    endcode=(R/'wrapper.exit').read_text(encoding='ascii').strip()
    check('actual wrapper exit',endcode,'0')
    check('private record regular',RC.resolve(strict=True)==RC and RC.is_file() and RC.stat().st_nlink==1)
    lines=RC.read_bytes().decode('utf8').splitlines()
    check('framing',len(lines),25)
    head=re.fullmatch(r'PC_START (\S+) MODE run TOOL_SHA256 ([a-f0-9]{64})',lines[0])
    tail=re.fullmatch(r'PC_END (\S+) EXIT (\d+)',lines[-1])
    check('true wrapper begin and end',head is not None and tail is not None)
    check('actual SSH exit',tail[2],'0')
    check('actual wrapper',head[2],sha(W))
    check('original role page',('C12 | exec | T5\\'+str(W.relative_to(T))+' | '+head[2]) in (X/'CARD27_SLOTPLAN118.md').read_text(encoding='utf8'))
    check('original request',sha(F),PIN)
    check('exact script path, no extra argument and same bytes',lines[1:5]==['SCRIPT '+str(F),'SCRIPT_SHA256 '+PIN,'ARGS []','--- remote output ---'])
    check('true successful endpoint',lines[-3:-1]==['END EXISTENCE_ONLY','--- end ---'])
    stamp=re.fullmatch(r'CARD27 (\S+) (\S+) IDENTITY_OK',lines[5])
    check('server guard',stamp is not None)
    start,end,first,last=map(datetime.fromisoformat,(head[1],tail[1],stamp[1],stamp[2]))
    check('timestamps',all(t.utcoffset() and t.utcoffset().total_seconds()==28800 for t in (start,end,first,last)) and start<=end and first<=last)
    console=(R/'console.txt').read_text(encoding='utf-8-sig').splitlines()
    check('stdout control and no added errors',console==lines[:5]+lines[-2:]+['record '+str(RC)])
    tags=('06','07','08')
    arms=('N1_0.1','N1b_0.1','N2_0.01','N2_0.1')
    states=('ALL','PARTIAL','NONE')
    result={}
    for i,tag in enumerate(tags):
        row=lines[6+i].split()
        check('marker '+tag,len(row)==4 and row[:2]==['MARK',tag] and row[2] in states and row[3] in ('True','False'))
        result[tag]=row[2:]
    check('finish',lines[9] in ('FINISH True','FINISH False'))
    for i,tag in enumerate(tags):
        for a,arm in enumerate(arms):
            row=lines[10+4*i+a].split()
            check('arm '+tag+' '+arm,len(row)==4 and row[:3]==['FINAL',tag,arm] and row[3] in states)
            result[tag].append(row[3])
    print('Evidence only. Wrapper lines 1-5, 6, 7-9, 10, 11-22, 23-25. All originals retained in domain.',file=log)
    for item in (RC,R/'wrapper.exit',R/'console.txt',X/'CARD27_SLOTPLAN118.md',X/'CLAIMS_CARD27_SLOTPLAN118.txt',R/'docgate.txt',R/'readback.txt'):
        print('local administrative evidence',item,sha(item),file=log)
    print('PC',head[1],tail[1],'WRAPPER',endcode,'SSH',tail[2],'CLEAN',file=log)
    for t in tags:print('COVERAGE',t,*result[t],file=log)
    print(lines[9],file=log)
    print('ADMIN_PASS',file=log)
with (R/'terminal.txt').open('x',encoding='utf8') as log:
    try:finish()
    except Exception as e:
        print('HOLD',type(e).__name__,traceback.extract_tb(e.__traceback__)[-1].lineno,file=log)
        raise SystemExit(1)