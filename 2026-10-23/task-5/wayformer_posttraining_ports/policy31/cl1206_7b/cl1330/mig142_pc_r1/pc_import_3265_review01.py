"""Original 142 custodian. PC-only WF142_IMPORT_ONLY evidence. Never executes the bound files."""
import datetime as dt, hashlib, json, re, sys, traceback
from pathlib import Path
T = Path(r'D:\Codex\2026-10-23\task-5')
HERE = Path(__file__).resolve().parent
P = T/'cl_mainline_operations_20261222'
D = P/'WF142_IMPORT_ONLY.md'
R = P/'CLAIMS_WF142_IMPORT_ONLY.txt'
DS = 'bf1f829b04756f934b784add12e83a0240a11304f9c2f4bf3ba5e28c9f99ffbe'
RS = 'b44189ad5e5ace4367c16297fe2db82abc8e89a246bbf5d1fa50de20c5435da9'
def digest(b):
    return hashlib.sha256(b).hexdigest()
def eq(label,actual,expected):
    print(label,'observed',actual,'expected',expected,flush=True)
    if actual!=expected:
        raise ValueError(label)
def run():
    print('PC_ONLY start',dt.datetime.now().astimezone().isoformat(),'source',digest(Path(__file__).read_bytes()))
    rb=R.read_bytes()
    eq('claims',digest(rb),RS)
    rc=rb.decode('utf-8-sig').splitlines()
    eq('final',rc[-1],'RESULT: PASS')
    eq('receipt binding',rc[1],'draft sha256 after fill: '+DS)
    db=D.read_bytes()
    eq('grant',digest(db),DS)
    doc=db.decode('utf-8-sig').splitlines()
    rows=[x.split(' | ') for x in doc if re.match(r'^C[0-9]+ \| ',x)]
    eq('sequence',[x[0] for x in rows],['C%02d'%i for i in range(1,50)])
    eq('unique files',len(set(x[2].casefold() for x in rows)),49)
    eq('receipt summary',rc[2],'claims: 49 (deferred to executor: 0)')
    bound={}
    for i,(tag,kind,name,sha) in enumerate(rows,1):
        target=T/name[3:]
        k='exec' if i in (15,37) else 'sha'
        expected=f'{tag} {k} {target} expected {sha} | observed {sha} | MATCH'
        eq(tag+' access/receipt', (name.startswith('T5\\') and target.is_relative_to(T) and '..' not in target.parts and
             'CHECK | pc | '+name in doc and kind==k and rc[i+2]==expected),True)
        eq(tag+' '+kind+' '+name,digest(target.read_bytes()),sha)
        bound[i]=target
    eq('exec roles', [x for x in doc if x.startswith('RUN | ')],['RUN | pc | '+rows[14][2],'RUN | 142 | '+rows[36][2]])
    eq('dispatch', '10.2.15.142 --script 指向 [C37] --timeout 600 单发一次' in doc[7], True)
    for i in (2,8,48):
        eq('prior receipt '+str(i),bound[i].read_text(encoding='utf-8-sig').splitlines()[-1],'RESULT: PASS')
    a=json.loads(bound[46].read_bytes())
    m=json.loads(bound[45].read_bytes())
    eq('install',(a['n'],m['n'],m['host'],a['exit_code'],m['rc'],a['result']['status'],a['result']['root']),
        (3265,3265,'10.2.15.142',0,0,'SOFTWARE_ONLY','/tmp3/thsxw_wf/wf1206'))
    eq('install trace',(a['ssh_meta'],a['stdout_sha256'],m['stdout_sha256'],a['request_sha256']),
        (rows[44][3],rows[43][3],rows[43][3],m['request_sha256']))
    eq('different request',m['request_sha256']!=rows[36][3],True)
    log=bound[15].parent/'ssh142_log'
    nums=sorted([int(p.name.split('_')[0]) for p in log.iterdir() if p.is_dir() and p.name.split('_')[0].isdigit()])
    print('number names only',len(nums),'latest',nums[-1],'post 3265',nums[3265:][-8:])
    print('Other calls not opened. In-flight and withdrawal require custodian and coordinator context. No slot or execution.')
    print('PC_BINDINGS_MATCH 47 sha + 2 exec',dt.datetime.now().astimezone().isoformat())
if __name__=='__main__':
    with (HERE/'records'/'pc_import_3265_review01.txt').open('x',encoding='utf-8') as f:
        sys.stdout=f
        try:
            run()
        except BaseException:
            traceback.print_exc(file=f)
            raise
        finally:
            sys.stdout=sys.__stdout__
