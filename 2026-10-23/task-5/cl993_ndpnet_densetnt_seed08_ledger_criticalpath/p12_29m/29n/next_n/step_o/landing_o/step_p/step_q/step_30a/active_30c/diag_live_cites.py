"""Administrative diagnosis only. No submitted code path or change to original bytes."""
import hashlib,sys,contextlib,io,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b):return hashlib.sha256(b).hexdigest()
def match(p,h):
    if p.resolve()!=p or sha(p.read_bytes())!=h:raise ValueError
def missing(p):
    try:p.lstat()
    except FileNotFoundError:return True
    return False
def inspect():
    match(Path(__file__),sys.argv[1])
    match(D/'instance_live30c.py','8abd881cdd0fa2a929b2285192b2c4473b4196cb753d9df5e36418711ef7af27')
    match(D/'run_live30c.py','5a6195b520226dc2d1b88162c051cfe8161fc643e7dffc8dc65fadc159ad3fde')
    match(D/'page_live30c_r2.py','21bf28917d8bbbfda6ebf82a6b72d94a8f6c1659ac161234fe8ae4f6acca0266')
    match(T/'cl_mainline_coord_resume_20261226/takeover/DT_OBSERVE_30O_r2.md','dca8f06db94bfc7f5101dc383b830b19b3a65a5568c3cb889334b4f369ebc107')
    match(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_OBSERVE_30O_r2.txt','74ef39065433830b878aaad52d5d7d28a4467416ee3e16f7d814571c6a7d9909')
    sys.path.insert(0,str(D))
    import instance_live30c as z
    u=z.p.s.owner()
    result={}
    with z.held_tree(u) as (root,_),z.p.held(root/'records',u):
        rec=root/'records'
        result['issued_absent']=missing(root/'issued.json')
        result['request_absent']=missing(root/'REQUEST_LIVE.sh')
        result['slot_absent']=missing(root/'ssh_log'/z.j.serial(1))
        result['index_absent']=missing(root/'ssh_log'/'index.jsonl')
        result['intent_absent']=missing(rec/'intent.json')
        result['after_absent']=missing(rec/'after.json')
        result['accepted_absent']=missing(rec/'accepted.json')
        val=lambda n:z.x.read(rec,u,n)
        result['gate_rc']=int(val('gate.exit'))
        result['err_empty']=val('gate.err')==b''
        raw=val('gate.out').decode('utf8','replace')
        result['summary']=re.findall(r'SUMMARY entries=(\d+) refusals=(\d+)',raw)
        with z.x.inherited(rec/'CLAIMS_access.txt',u,False):
            c=(rec/'CLAIMS_access.txt').read_text('utf-8-sig').splitlines()
        rows=val('access.md').decode('utf8').splitlines()
        result['PLAN_ALERT']=[]
        for line in c:
            if 'MATCH' in line:continue
            if 'line' in line.lower() or 'plan' in line.lower() or 'REFUS' in line or '缺' in line:
                result['PLAN_ALERT'].append((re.findall(r'(?:line[ :]*|L|行|第)\s*([0-9]{1,3})',line),re.findall(r'\bC[0-9]+\b',line),[key for key in ('line','plan','REFUSE','expect','missing','citation','uncited','without','not','missing-plan','mandatory','requires','unresolved') if key in line.lower()]))
        result['before_access']=[(i+1,re.findall(r'\[(C[0-9]+)\]',l)) for i,l in enumerate(rows[:rows.index(chr(96)*3+'access')])]
        result['claim_summary']=c[-1].strip()=='RESULT: REFUSE'
        result['request_pinned']=sha(val('review.sh')) in c[c.index(next(line for line in c if 'C02' in line and 'exec' in line))] if any('C02' in line and 'exec' in line for line in c) else False
        result['stage_gate_only']=b'"stage":"GATE"' in val('after.json')
        result['template_unmodified']=sha((D/'pair_live30c.py.in').read_bytes())=='826ddfed616c6a2b1b6f98da9347668db2697128e76e164df40038a2affa4e0e'
    return result
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=inspect()
    print(result)
except BaseException as e:
    print('STOP DIAGNOSTIC',type(e).__name__)
    sys.exit(1)
