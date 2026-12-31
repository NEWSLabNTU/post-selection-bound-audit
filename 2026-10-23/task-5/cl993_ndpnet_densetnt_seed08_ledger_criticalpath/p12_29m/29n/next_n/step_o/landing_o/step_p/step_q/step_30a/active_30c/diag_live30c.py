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
            body,fixed=val('access.md').decode().split(chr(96)*3+'claims\n',1)
            defs=set(re.findall(r'^(C\d+) \| ',fixed,re.M))
            refs=set(re.findall(r'\[(C\d+)\]',body))
            result['undeclared']=sorted(refs-defs)
            result['orphan']=sorted(defs-refs)
            result['status']=[]
            for l in raw.splitlines()+lines:
                if 'MATCH' in l and 'MISMATCH' not in l:continue
                if not re.search('REFUS|FAIL|ERROR|REJECT|CIT|缺|未|无|拒|不合|新版|未声明|引用|引证|无效|问题|supersed|plan|unbound|duplicate|orphan|missing|unknown|undeclare',l,re.I):continue
                words=re.findall(r'(?i)\b(?:C\d{1,5}|L\d{1,4}|REFUSE[D]?|FAIL|ERROR|REJECT|plan|superseded|orphan|unknown|missing|exec|citation|unbound|undeclared|duplicate|uncited|declaration|invalid|resolution|unclaimed|absent|unresolved|undeclared-cite|unexpected|line|lines|without|incomplete|unregistered|sha|not|forbidden|result|scope|access|mismatch|conflict)\b|[一-龥]+',l)
                result['status'].append(words[:18])
            result['status']=result['status'][:10]
    return result
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=inspect()
    print(result)
except BaseException as e:
    print('STOP DIAGNOSTIC',type(e).__name__)
    sys.exit(1)
