"""Pinned PC administrative documents only. Do not follow the embedded source inventories."""
from pathlib import Path
import hashlib,re,json,ast
W=Path(__file__).resolve().parent
T=Path.cwd()
order=T/'cl_mainline_coord_resume_20261226/takeover/READ_118_D01_RULES_20261228_r2.md'
claims=T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_READ_118_D01_RULES_20261228_r2.txt'
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_o.txt').open('x',encoding='utf-8') as out:
    def check(k,v,expected):
        print(k,'observed',v,'expected',expected,file=out,flush=True)
        if v!=expected:raise SystemExit('stop '+k)
    def read(p,expected):
        b=p.read_bytes()
        check(str(p.relative_to(T)),sha(b),expected)
        return b
    def receipt(data,pin,k):
        rows=data.decode('utf-8-sig').splitlines()
        check(k+' last',rows[-1],'RESULT: PASS')
        check(k+' body',[l for l in rows if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pin])
    receipt(read(claims,'4b321fd12d1e4f62363cbbd52cd9c37c97e06ef4dc8496a25c21aa7586be96e3'),'1cc46c2b9a61040173745190a86458767224a0b6c042c65a05dcc7cef15bca05','dispatch')
    b=read(order,'1cc46c2b9a61040173745190a86458767224a0b6c042c65a05dcc7cef15bca05')
    body=b.decode('utf-8-sig').replace('\r\n','\n')
    rows=re.findall(r'^(C\d+) \| (?:sha|exec) \| T5\\([^\r\n|]+?) \| ([0-9a-f]{64})$',body,re.M)
    check('ids',sorted(k for k,_,_ in rows),["C13","C1800","C2042","C2043","C2048","C2457","C2461","C27","C3076","C3083","C3086","C3166","C3221","C3229","C3351","C3356","C3357","C3358","C3359","C3360","C3361","C3365","C3366","C3367","C3368","C3369","C3370","C3371","C3372","C3373","C3374"])
    check('count',len(rows),31)
    src={k:(T/p,d) for k,p,d in rows}
    buf={k:read(p,d) for k,(p,d) in src.items()}
    rows=buf['C3356'].decode().splitlines()
    check('D01 command',rows[1:3],['SCRIPT '+str(src['C3221'][0]),'SCRIPT_SHA256 '+src['C3221'][1]])
    check('terminal order',[l.split()[0] for l in rows[8:12]],['BEGIN','PROCESS_EXIT','REVIEW','END_08_DIAG'])
    a,b,c,d=[json.loads(l.split(' ',1)[1]) for l in rows[8:12]]
    check('same D01',[x['stage'] for x in (a,b,c,d)],['D01']*4)
    check('original',[b['rc'],c['rc'],c['state'],c['workers'],d['rc'],rows[-2]],[3,3,'criteria_stop',3,3,'SSH_EXIT 3'])
    check('review pin',bool(re.fullmatch('[0-9a-f]{64}',c['proof'])),True)
    check('matched admin',buf['C3357'].decode().splitlines()[-1].startswith('ADMIN_ONLY D01 criteria_stop '),True)
    check('admin transcript pin',src['C3356'][1] in buf['C3357'].decode(),True)
    receipt(buf['C3359'],src['C3358'][1],'prepare')
    check('exe',re.findall(r'^(C\d+) \| exec \|',body,re.M),['C2042','C2043','C3365'])
    check('first',buf['C3365'].splitlines()[0],b'nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?')
    m=ast.parse('\n'.join(buf['C3365'].decode().splitlines()[4:-1]))
    v=next(ast.literal_eval(n.value) for n in m.body if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='BOUND')
    check('raw review pinned',v['proof']==c['proof'],True)
    check('same case',[v['case']['group'],v['case']['seed'],v['case']['stamped_by'],v['rc']],['DEV08_CAUSE28_R2',20261008,'D01',3])
    check('plan bound',src['C3366'][1] in buf['C3367'].decode(),True)
    check('PC outcome','Synthetic 1 positive and 7 expected denials.' in buf['C3368'].decode(),True)
    check('unused transcript',__import__('os').path.lexists(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01_flags01.txt'),False)
    print('31 bindings. Original stop retained. Read-only candidate. No site action.',file=out)
