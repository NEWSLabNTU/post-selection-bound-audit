"""NW, 28D. Only a citation and command record. No application imports or study access."""
from pathlib import Path
import ast, contextlib, hashlib, json, re, traceback
D = Path(__file__).resolve().parent
T = D.parents[1]
R = D/'records'
SHA = lambda raw: hashlib.sha256(raw).hexdigest()


def eq(k, actual, expected):
    print(k, 'observed', actual, 'expected', expected, flush=True)
    if actual != expected:
        raise ValueError(k)


def main():
    data=(R/'inputs_nw.json').read_bytes()
    eq('NW command record',SHA(data),'29892ee9a756037c512f369a02bb2beeba44138c7e668067ad5aed3196beaa42')
    record=json.loads(data)
    print('Codex 28D only, PowerShell command texts 1-19. First two transcribed from this turn, rest from the live helper. No archived logs.')
    risk=set('remove-item clear-content set-content copy-item rename-item move-item del erase rmdir rd rm move mv ren format stop-process kill shutdown start-process sudo ssh scp sftp iex invoke-command invoke-expression invoke-webrequest curl wget git robocopy rsync'.split())
    print('listed heads',sorted(risk))
    found=[]
    for i,s in enumerate([record['path_environment_and_filters']]+record['local_commands']):
        text=s
        heads=re.findall(r'(?:^|[;\n|{&(])\s*([A-Za-z][\w-]*)',text)
        print('input',i,','.join(heads))
        found.extend((i,h) for h in heads if h.lower() in risk)
    eq('destructive/host heads',found,[])
    ast_names=[ast.unparse(n.func) for n in ast.walk(ast.parse(Path(__file__).read_bytes())) if isinstance(n,ast.Call)]
    eq('listed Python risk calls',[n for n in ast_names if n.split('.')[-1] in
        'unlink remove rmdir rmtree rename move exec eval popen Popen run system connect kill'.split()],[])
    refs={k:(T/p,h) for k,p,h in record['premises']}
    for first,second in [('C101','C102'),('C103','C104'),('C106','C107'),('C109','C110')]:
        p,h=refs[second]
        q,expected=refs[first]
        r=p.read_bytes()
        eq(second+' receipt SHA',SHA(r),h)
        eq(second+' end',r.decode('utf8').splitlines()[-1],'RESULT: PASS')
        eq(second+' fill',r.decode('utf8').splitlines()[1],'draft sha256 after fill: '+expected)
        eq(first+' document SHA',SHA(q.read_bytes()),expected)
    for k,p,h in record['premises']:
        n=int(k[1:])
        role=('前提 §0' if n in (101,102,103,104,105,106,107) else
              '前提 §1' if n in (109,110,112,113,114) else
              '前提 §2/3' if n in (111,115,116,117,118,119,120,121,122) else
              '工具 §4' if n in (123,124,125) else '背景 §0')
        print(role,k,p)
        if n not in (101,102,103,104,106,107,109,110):
            eq(k+' ordinary text/source SHA',SHA((T/p).read_bytes()),h)
    print('背景 源码名称与接口定位，不作实安装证据，均相对 wayformer_posttraining_ports')
    for p in ('wf_compat.py','policy31/one_window_smoke.py','policy31/cl1012_r1/l_contract.py',
              'policy31/cl1012_r1/run_pipeline_r4.py','policy31/cl1012_r1/bound_launch_r4.py',
              'policy31/cl1012_r1/stage_wrapper_r2.py','policy31/cl1012_r1/package_cl1012_r2.py',
              'policy31/cl1025_postfit/d2_lib.py','policy31/cl1025_postfit/d2_dayseries.py',
              'policy31/cl1025_postfit/d2_dayseries_b.py'):
        print('背景',p)
    for name in ('cache41','subset41','reference41','read60','identity41','bind41'):
        print('背景 policy31/cl1134_xhost/'+name+'.py')
    for name in ('cl1012_r1/CLAIMS_REPORT_CL1012_PRERELEASE_CPU_r2','cl1019_fit/CLAIMS_REPORT_CL1019_WF31_FIT_r2',
                 'cl1085_d2b_formal/CLAIMS_REPORT_CL1085_WF_D2B_FORMAL_r3','cl1116_xhost/CLAIMS_REPORT_CL1116_STEP1_READONLY_A01'):
        print('背景 policy31/'+name+'.txt administrative markers only')
    print('工具 current 07 skill definitions, Python stdlib, PowerShell, apply_patch, cite_nw.py, records/inputs_nw.json, records/citations.txt')
    print('Only listed literal command heads. Edits and later report generation and gating manual. No study reader, site call, or old archive.')
    print('PASS PC documentary scope only')


if __name__=='__main__':
    with (R/'citations.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try: main()
        except Exception:
            traceback.print_exc()
            raise
