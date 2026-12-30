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
import subprocess
def put(q,raw):
    with q.open('xb') as f:
        guard(f.write(raw)==len(raw))
        f.flush()
        os.fsync(f.fileno())
    guard(q.read_bytes()==raw)
def canonical(o):
    return json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=True).encode('ascii')
def main():
    guard(os.name=='nt' and sys.flags.isolated and __debug__ and sys.dont_write_bytecode)
    guard(len(sys.argv)==4 and h(Path(__file__).read_bytes())==sys.argv[1])
    guard(os.getenv('CL06_PRIVATE_ACL')=='SINGLE_CURRENT_ACCOUNT')
    base=Path('cl_mainline_coord_resume_20261226/takeover').absolute()
    dst=base/'pc_log_holding_30k'
    marker=dst/'pc_consumed.json'
    guard(dst.resolve(strict=True)==dst and not dst.is_junction() and not dst.is_symlink())
    rules=base/'P06_LOG_STAGE_30L_r4.md'
    ack=base/'CLAIMS_P06_LOG_STAGE_30L_r4.txt'
    release=rules.read_bytes()
    valid=ack.read_bytes()
    guard(h(release)==sys.argv[2] and h(valid)==sys.argv[3] and sys.argv[2].encode() in valid and valid.splitlines()[-1]==b'RESULT: PASS')
    guard(sys.argv[1].encode() in release and b'P06_LOG_STAGE_30L_r4' in release)
    ref={"P06_AUTH_30J":["cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md","f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"],"cP06_AUTH_30J":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt","2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"],"P06_ISSUE_PREP_30K":["cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md","3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"],"cP06_ISSUE_PREP_30K":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt","3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"],"o06j":["cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json","78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"],"pi6279":["cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md","11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35"],"sp6gen":["cl_mainline_coord_resume_20261226/takeover/records/p06_stage_30l.py","d207d81caff6b48021b698e4b05927218035a5fee21d46d07d21a9f36631ee99"],"sp6gent":["cl_mainline_coord_resume_20261226/takeover/records/p06_stage_30l.txt","5e6085edd10652b0c919c17682944e6d0ae7e7b82c85fbf063e03056cb2747ab"],"sp6sh":["cl_mainline_coord_resume_20261226/takeover/records/P06_INITIAL_30K.sh.in","0a83a0582bf7d9d1ff68b949f24c2a6af3b97c7fbc8d209a3e174633ed9cf843"],"C3895":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"eK0":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh.in","c7991e9e893c7fc68a45abd6da0e4224386e4a370bba1c8a897c2a3658554d29"],"eK1":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md","9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82"],"eK2":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt","1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d"],"custK":["cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.py","afd4fc3f74cc0fdc1675a4afc6d08b055c596f2d4de01c30fed94ac58466ae9a"],"custKt":["cl_mainline_coord_resume_20261226/takeover/records/custodian_initial_30k.txt","150b03f6023cba7e86a73d69a3247121e43307152d5d24761cd481d0715feede"],"priorPCC48":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/gen_real_f3.py","ef29b3e02041055af83e7833794cd692fde41ff27d250463412d589ab50fcb0d"],"priorPCC50":["cl1001_wayformer_s07_s08_f3_scoring_prep/exec/reconcile_real_f3.py","48be03d174fdf95f9ce12b864f319be13acdc409be8e2e1e5c99e5642bfe52be"],"logio":["cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"]}
    for name,(q,sha) in ref.items():guard(h(Path(q).read_bytes())==sha)
    guard(not (dst/'ssh_log').exists() and not marker.exists())
    meta=(dst/'meta_pre.json').read_bytes()
    m=json.loads(meta)
    initial=(dst/'local_head.json').read_bytes()
    head=json.loads(initial)
    guard(h(initial)==m['pc_receipt'] and m['scope']==head['scope']=='01_s06_f3')
    guard(m['labels'] is False and not m['issued'] and not head['reservation'])
    guard(head['path']=='cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md')
    guard(m['src_sha']==ref['sp6sh'][1] and m['adapter']==ref['C3895'][1])
    adapter=dst/'ssh_log.py'
    script=dst/'stage.sh'
    source=Path(head['path']).absolute()
    for q in (adapter,script,source,dst/'meta_pre.json',dst/'local_head.json'):
        guard(q.resolve(strict=True)==q and not q.is_symlink() and q.stat().st_nlink==1)
    with opened(source) as f,opened(adapter) as g,opened(script) as sc:
        old=os.fstat(f.fileno())
        body=f.read()
        request=sc.read()
        guard(h(g.read())==ref['C3895'][1] and h(request)==m['script'])
        guard([old.st_dev,old.st_ino,old.st_mtime_ns]==head['identity'] and os.path.samestat(old,source.stat()))
        guard(head['pc_head']['prefix']==h(body) and head['pc_head']['length']==len(body))
        code=Path(ref['sp6sh'][0]).read_text(encoding='ascii')
        src=ast.parse(Path(ref['logio'][0]).read_text(encoding='utf-8-sig'))
        fn,=[n for n in src.body if isinstance(n,ast.FunctionDef) and n.name=='log_row']
        pats={n.targets[0].id:ast.literal_eval(n.value.args[0]) for n in ast.walk(fn)
              if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('heads','table')}
        import base64,zlib
        vals={'SIZE':str(len(body)),'LAST':str(head['pc_head']['last']),'SHA':h(body),'TABLE':ascii(pats['table']),'HEADS':ascii(pats['heads']),'DATA':base64.b64encode(zlib.compress(body,9)).decode('ascii')}
        for k,v in vals.items():code=code.replace('@@'+k+'@@',v)
        guard(request==(code.rstrip('\n')+'\n').encode('ascii'))
        guard(time.time()<datetime.datetime.fromisoformat('2026-12-30T15:15:00+08:00').timestamp())
        put(marker,canonical(dict(at_ns=time.time_ns(),role='pc_sole_log_holder',scope=m['scope'],request=h(request),order=h(release),receipt=h(valid))))
        cmd=[sys.executable,'-I','-B','-X','utf8',str(adapter),'10.4.42.241','--script',str(script),'--timeout','70']
        proc=subprocess.run(cmd,capture_output=True,stdin=subprocess.DEVNULL)
        put(dst/'outer_stdout.bin',proc.stdout)
        put(dst/'outer_stderr.bin',proc.stderr)
        put(dst/'outer_exit.json',canonical(dict(at_ns=time.time_ns(),rc=proc.returncode)))
        audit=dst/'ssh_log'
        q=audit/'0001_10.4.42.241'
        z=(q/'meta.json').read_bytes()
        entry=json.loads(z)
        guard(entry==json.loads((audit/'index.jsonl').read_bytes()) and entry['n']==1 and entry['host']=='10.4.42.241' and entry['request_sha256']==h(request))
        guard((q/'request.txt').read_bytes().replace(b'\r\n',b'\n')==request)
        out=(q/'stdout.txt').read_bytes()
        err=(q/'stderr.txt').read_bytes()
        guard(h(out)==entry['stdout_sha256'] and h(err)==entry['stderr_sha256'])
        print('P06_LOG_STAGE_30L_r4 private #0001',entry['start'],entry['end'],'outer',proc.returncode,'station',entry['rc'],'stderr_empty',not err)
        guard(proc.returncode==entry['rc']==0 and not err and not proc.stderr and len(out.splitlines())==1)
        result=json.loads(out)
        guard(canonical(result)+b'\n'==out and result['station_head']==head['pc_head'] and result['scope']==m['scope'])
        guard(result['status']=='STAGED_PRIVATE' and result['reservation'] is False)
        info=result['station_log']
        guard(info['real']=='/home/thsxw/cl829_mtr_scoring/desk_f3_30k_01/ACCESS_LOG.md' and info['length']==len(body) and info['writable'] is True)
        guard(os.path.samestat(source.stat(),old) and source.stat().st_mtime_ns==old.st_mtime_ns)
        put(dst/'holder_pair.json',canonical(dict(pc=head['pc_head'],observed=result,head_origin=h(initial),observed_origin=h(out),meta=h(z),order=h(release),received_ns=time.time_ns())))
    print('STAGED_PRIVATE. Original parser, stable PC identity, station readback and both locked heads match. No reservation, no label or business call.')
if __name__=='__main__':
    try:main()
    except BaseException as exc:
        t=exc.__traceback__
        while t.tb_next:t=t.tb_next
        print('HOLD',type(exc).__name__,t.tb_lineno)
        sys.exit(2)
