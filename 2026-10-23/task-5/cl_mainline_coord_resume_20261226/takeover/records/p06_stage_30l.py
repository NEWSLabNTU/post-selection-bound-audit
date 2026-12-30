# PC authority -- offline initial checkpoint. Only aggregate success leaves this process.
# Scope: P06 01_s06_f3. Snapshot is not a reservation or release.
import os,sys,ctypes as ct,msvcrt,hashlib,ast,io,re,json,stat,time
from pathlib import Path
from ctypes import wintypes as wt
import datetime
def guard(a):
    if not a: raise RuntimeError("administrative checkpoint")
def h(b):return hashlib.sha256(b).hexdigest()
K=ct.WinDLL('kernel32',use_last_error=True)
def opened(p):
    f=K.CreateFileW
    f.argtypes=[wt.LPCWSTR,wt.DWORD,wt.DWORD,ct.c_void_p,wt.DWORD,wt.DWORD,ct.c_void_p]
    f.restype=wt.HANDLE
    handle=f(str(p),0x80000000,1,None,3,0x00200000,None)
    guard(handle not in (None,ct.c_void_p(-1).value))
    return os.fdopen(msvcrt.open_osfhandle(handle,os.O_RDONLY|os.O_BINARY),'rb')
def main():
    guard(os.name=='nt' and sys.flags.isolated and __debug__ and sys.dont_write_bytecode)
    guard(len(sys.argv)==2 and h(Path(__file__).read_bytes())==sys.argv[1])
    fs={"P06_AUTH_30J":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"cP06_AUTH_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"o06j":["cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json","78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"],"logio":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"pi6279":["cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],"eK1":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md","9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"],"eK2":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt","1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d"],"priorPCC48":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_f3.py","ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d"],"priorPCC50":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py","48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be"]}
    fs.update({"sp6sh":["cl_mainline_coord_resume_20261226/takeover/records/P06_INITIAL_30K.sh.in","0a83a0582bf7d9d1ff68b949f24c2a6af3b97c7fbc8d209a3e174633ed9cf843"],"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"custK":["cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.py","afd4fc3f74cc0fdc1675a4afc6d08b055c596f2d4de01c30fed94ac58466ae9a"],"custKt":["cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.txt","150b03f6023cba7e86a73d69a3247121e43307152d5d24761cd481d0715feede"],"P06_ISSUE_PREP_30K":["cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md","3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"],"cP06_ISSUE_PREP_30K":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt","3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"]})
    items={}
    for k,(f,ref) in fs.items():
        raw=Path(f).read_bytes()
        guard(h(raw)==ref)
        items[k]=raw
    for s,t in [('P06_AUTH_30J','cP06_AUTH_30J'),('eK1','eK2')]:
        guard(h(items[s]).encode() in items[t] and items[t].splitlines()[-1]==b'RESULT: PASS')
    ask=json.loads(items["o06j"])["userMessage"]["content"][0]["text"]
    answer,=json.loads(ask.splitlines()[1])
    guard(answer['answer']=='批准，仅限 06 这一笔判定' and '01_s06_f3' in answer['question'] and '795' in answer['question'])
    src=ast.parse(items['logio'].decode('utf-8-sig'))
    fn,=[n for n in src.body if isinstance(n,ast.FunctionDef) and n.name=='log_row']
    pats={n.targets[0].id:ast.literal_eval(n.value.args[0]) for n in ast.walk(fn)
          if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('heads','table')}
    guard(set(pats)=={'table','heads'})
    rel='cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
    guard(all(rel.encode() in items[k] for k in ('priorPCC48','priorPCC50')))
    p=Path(rel).absolute()
    dst=Path('cl_mainline_coord_resume_20261226/takeover')/'pc_log_holding_30k'
    guard(dst.is_dir() and not dst.is_junction() and not dst.is_symlink())
    guard(p.resolve(strict=True)==p and not p.is_symlink() and not p.parent.is_junction())
    with opened(p) as file:
        a=os.fstat(file.fileno())
        guard(stat.S_ISREG(a.st_mode) and a.st_nlink==1 and os.path.samestat(a,p.stat()))
        t0=time.time_ns()
        data=file.read()
        text=io.TextIOWrapper(io.BytesIO(data),encoding="utf-8",newline=None).read()
        seq=[int(v) for x in ('table','heads') for v in re.findall(pats[x],text,re.M)]
        last=max(seq,default=0)
        b=os.fstat(file.fileno())
        guard(last>0 and os.path.samestat(a,b) and os.path.samestat(b,p.stat()) and a.st_size==len(data)==b.st_size and a.st_mtime_ns==b.st_mtime_ns)
        rec=dict(scope='01_s06_f3',reservation=False,captured_ns=t0,checked_ns=time.time_ns(),source=h(items['logio']),
                 path=rel,identity=[a.st_dev,a.st_ino,a.st_mtime_ns],pc_head=dict(last=last,length=len(data),prefix=h(data)))
        import base64,zlib
        old=json.loads((dst/'local_head.json').read_bytes())
        for k in ('scope','reservation','identity','pc_head','path','source'):
            guard(rec[k]==old[k])
        guard(os.getenv('CL06_PRIVATE_ACL')=='SINGLE_CURRENT_ACCOUNT')
        guard(not (dst/'ssh_log').exists())
        vals={'SIZE':str(len(data)), 'LAST':str(last), 'SHA':h(data), 'TABLE':ascii(pats['table']), 'HEADS':ascii(pats['heads']), 'DATA':base64.b64encode(zlib.compress(data,9)).decode('ascii')}
        code=items['sp6sh'].decode('ascii')
        for k,v in vals.items():
            token='@@'+k+'@@'
            guard(code.count(token)==1)
            code=code.replace(token,v)
        guard('@@' not in code and '\r' not in code)
        code=code.rstrip('\n')+'\n'
        compile(code.split("<<'PC_F3_STAGE'\n")[1].rsplit('\nPC_F3_STAGE',1)[0],'<holder>','exec')
        guard(base64.b64encode(zlib.compress(data,9)).decode('ascii')==vals['DATA'])
        scope={'__file__':str(dst/'ssh_log.py'),'__name__':'check_only'}
        exec(compile(items['C3895'],'<wrapper>','exec'),scope)
        guard(not scope['DENY'].search(code) and not scope['RM'].search(code))
        guard(os.path.samestat(a,p.stat()) and a.st_mtime_ns==p.stat().st_mtime_ns)
        payload=code.encode('ascii')
        plan=dict(src_sha=h(items['sp6sh']),pc_receipt=h((dst/'local_head.json').read_bytes()),scope=rec['scope'],script=h(payload),adapter=h(items['C3895']),pc_checkpoint=old['checked_ns'],issued=False,labels=False)
        for k,item in [('ssh_log.py',items['C3895']),('stage.sh',payload),('meta_pre.json',json.dumps(plan,sort_keys=True,separators=(',',':')).encode('ascii'))]:
            dest=dst/k
            with dest.open('xb') as f:
                guard(f.write(item)==len(item));f.flush();os.fsync(f.fileno())
            guard(dest.read_bytes()==item and dest.stat().st_nlink==1)
    print("P06 F3 one-use administrative stage ready. Stable PC source identity, byte prefix, original number parser, scope and original isolated audit wrapper verified. Private copy only. No station call or reservation.")
if __name__=='__main__':
    try:main()
    except BaseException as exc:
        t=exc.__traceback__
        while t.tb_next:t=t.tb_next
        print('LOCAL_HOLD',type(exc).__name__,t.tb_lineno)
        sys.exit(2)
