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
    match(D/'instance_obs30c.py','f10a0b470374594e42e3e23b84504c3f0b2593d7446b9481602f77f98d8b339d')
    match(D/'observe30c.py','0355dbcb8dfd11484ab2d4d6f98bc3e74a2161fe845cae34bff521a90188bac0')
    match(D/'page_obs30c.py','6814a749ef968ea53d45a91d283023c20b92975e46993bfbed52f195a5d5b5b3')
    match(T/'cl_mainline_coord_resume_20261226/takeover/DT_OBSERVE_30C.md','da199c90b53e928959349a0b2b4c846714d310ca4fef1f4aca96b0376b0da5e8')
    match(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_OBSERVE_30C.txt','1106233ec84dd2e332aae667c3fd3edd7d920b8e938c68e071e6ca627d473486')
    sys.path.insert(0,str(D))
    import instance_obs30c as z
    u=z.p.s.owner()
    result={}
    with z.held_tree(u) as (root,_),z.p.held(root/'records',u):
        rec=root/'records'
        result['issued_absent']=missing(root/'issued.json')
        result['request_absent']=missing(root/'REQUEST_PID.sh')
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
        result['refusal_count']=len(re.findall(r'REFUS|REJECT|FAIL',raw))
        if not missing(rec/'CLAIMS_access.txt'):
            with z.x.inherited(rec/'CLAIMS_access.txt',u,False):
                lines=(rec/'CLAIMS_access.txt').read_text('utf-8-sig').splitlines()
            result['pass']=lines[-1]=='RESULT: PASS'
            result['has_refusal']='REFUS' in lines[-1]
            result['codes']=sorted(set(re.findall(r'\b(?:P|G|V|E)\d{1,4}\b','\n'.join(lines)+raw)))
            result['line_ids']=sorted(set(re.findall(r'(?:line |L|行|第)\s*(\d+)',raw+'\n'+'\n'.join(lines))))
            result['categories']=[k for k in ('citation','unresolved','plan','unsupported','SUPERSEDED','superseded','新增','无引证','漏引','漏列','无来源','缺少','绝对路径','无效','不匹配','缺引','未覆盖','引证','引用','新版','MATCH','access','NO CITE','missing','缺失','拒绝','未标注','未声明','未列','缺方案') if k in raw+'\n'+'\n'.join(lines)]
            result['exec_matched']=sum(' exec ' in line and line.endswith('MATCH') for line in lines)
    return result
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=inspect()
    print(result)
except BaseException as e:
    print('STOP DIAGNOSTIC',type(e).__name__)
    sys.exit(1)
