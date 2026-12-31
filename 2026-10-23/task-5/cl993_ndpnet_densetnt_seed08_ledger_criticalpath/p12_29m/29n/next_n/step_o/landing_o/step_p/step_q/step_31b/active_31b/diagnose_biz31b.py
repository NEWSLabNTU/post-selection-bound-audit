"""A single read of the original PC issuance record, no remote access or PID check."""
import contextlib,sys,datetime,hashlib,json,io
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
G='dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(ok):
    if not ok:raise ValueError('notice')
def main():
    need(Path.cwd()==D.parents[9] and sha(Path(__file__).read_bytes())==sys.argv[1])
    need(sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode)
    for name,pin in [["private_o.py","d8fc4ff65da2cbff56730319242817fa1a161c80b6bd42d905f4da5fb4b758aa"],["seal_o.py","fcf6cec345843e65ff4077a93711548255cbe2fd92c1a63950f7c37dc5fb505f"],["custody_o.py","cb8a653ad2021e064ca927bde8e703f4ec7273b46ce5f344f3da9f1f3f6d4978"],["journal_o.py","e2c855c132d31e96eb197880065341ab8e0a46dfdac000a69856e7c27e08e068"]]:
        need((W/name).resolve()==W/name and sha((W/name).read_bytes())==pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p,j=x.p,x.j
    need(p.D==W and j.DOMAIN=='P12_DT_31B_AUDIT01')
    u=p.s.owner()
    import re
    with p.chain(u) as (root,seq):
        support=root.with_name(root.name+'_support')
        safe=support/'business31b'
        rec=safe/'records'
        def missing(q):
            try:q.lstat()
            except FileNotFoundError:return True
            return False
        with p.held(support,u),p.held(safe,u),p.held(rec,u):
            v=lambda n:x.read(rec,u,n)
            r={'rc':int(v('v6.exit')),'err_empty':v('v6.err')==b'','no_intent':missing(rec/'receipt.intent'),
               'no_second':all(missing(root/q) for q in ('issued2.json','registration2.json','CONTROL_AND_RUN.sh','wait2.json','retained2.json')),
               'no_journal':missing(root/'ssh_log'/j.serial(2))}
            done=json.loads(v('driver.post'))
            r['v6_stage']=done['stage']=='V6'
            r['failed_field']=re.findall(r'ValueError: (v6(?:-access|-receipt)?|unused|before)',done['stderr'])
            raw=v('v6.out').decode('utf8','replace')
            r['summary']=re.findall(r'SUMMARY entries=(\d+) refusals=(\d+)',raw)
            ack=support/'CLAIMS_DT_CONTROL_ACCESS_31B1.txt'
            if not missing(ack):
                with x.inherited(ack,u,False):
                    lines=ack.read_text('utf-8-sig').splitlines()
                r['pass']=lines[-1]=='RESULT: PASS'
                r['exec_matched']=sum(' exec ' in s and s.endswith('MATCH') for s in lines)
                raw+='\n'+'\n'.join(lines)
            r['category']=[]
            for line in raw.splitlines():
                if 'MATCH' in line and 'MISMATCH' not in line:continue
                if not re.search('REFUS|FAIL|ERROR|REJECT|CIT|缺|未|无|拒|不合|新版|未声明|引用|引证|无效|问题|supersed|plan|unbound|duplicate|orphan|missing|unknown|undeclare',line,re.I):continue
                words=re.findall(r'(?i)\b(?:C\d{1,5}|L\d{1,4}|REFUSE[D]?|FAIL|ERROR|REJECT|plan|superseded|orphan|unknown|missing|exec|citation|unbound|undeclared|duplicate|uncited|declaration|invalid|resolution|unclaimed|absent|unresolved|undeclared-cite|unexpected|line|lines|without|incomplete|unregistered|sha|not|forbidden|result|scope|access|mismatch|conflict)\b|[一-龥]+',line)
                r['category'].append(words[:18])
            r['category']=r['category'][:10]
            return r
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=main()
    print(result)
except BaseException as e:
    print('STOP DIAGNOSTIC',type(e).__name__)
    sys.exit(1)