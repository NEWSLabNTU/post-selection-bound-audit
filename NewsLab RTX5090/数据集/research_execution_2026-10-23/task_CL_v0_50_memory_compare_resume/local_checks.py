"""CL v0.50 step C local checks (Windows). Linux guard behaviour is NOT claimed here."""
import hashlib,json,py_compile,subprocess,sys,tempfile,time,types
from pathlib import Path
HERE=Path(__file__).resolve().parent;PKG=HERE/'package';D49=HERE.parent/'task_D_v0_49_memory_tensor_compare'
sys.path[:0]=[str(PKG/'C'),str(PKG)]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out={'python':sys.version,'platform':sys.platform,'checks':{}}
C=out['checks']

# 1. py_compile every .py (package and step scripts).
compiled={}
for p in sorted([*PKG.rglob('*.py'),*HERE.glob('*.py')]):
    try:py_compile.compile(str(p),cfile=str(Path(tempfile.gettempdir())/'cl50_pyc'/(p.name+'c')),doraise=True);compiled[p.relative_to(HERE).as_posix()]='OK'
    except py_compile.PyCompileError as exc:compiled[p.relative_to(HERE).as_posix()]=str(exc)
C['1_py_compile']={'pass':all(v=='OK' for v in compiled.values()),'files':compiled}

# 2. AST callsite binding on the server platform.py source, plus three counterexamples.
import child_policy
src=D49/'platform.py.source';text=src.read_text(encoding='utf-8')
assert sha(src)=='87e7d2f54b21b290b35dfa2bdcb66e4d80a275be8c9b6abd0fae3ceb3dd62547'
call=child_policy.platform_callsite(src)
orig="""            return subprocess.check_output(
                ['uname', '-p'],
                stderr=subprocess.DEVNULL,
                text=True,
            ).strip()"""
assert text.count(orig)==1
bad={'argv_differs':orig.replace("['uname', '-p']","['uname', '-a']"),
     'extra_keyword':orig.replace("text=True,","text=True,\n                timeout=5,"),
     'two_check_output':orig.replace("            ).strip()","            ).strip() or subprocess.check_output(['uname', '-p'], stderr=subprocess.DEVNULL, text=True)")}
tmp=Path(tempfile.mkdtemp(prefix='cl50_ast_'));neg={}
for name,repl in bad.items():
    p=tmp/(name+'.py');p.write_text(text.replace(orig,repl),encoding='utf-8')
    try:child_policy.platform_callsite(p);neg[name]={'rejected':False}
    except RuntimeError as exc:neg[name]={'rejected':True,'error':str(exc)}
C['2_platform_ast']={'pass':call=={'line':757,'end_line':761,'argv':['uname','-p']} and all(v['rejected'] for v in neg.values()),
    'callsite':call,'counterexamples':neg}

# 2b. Local-only simulation of callsite matching (local Python, not the server's 3.10; no child spawned).
copy=tmp/'platform.py';copy.write_text(text,encoding='utf-8')
pol=child_policy.SyncChildPolicy.__new__(child_policy.SyncChildPolicy)
pol.font_policy={'font_manager':{'path':'/nonexistent/font_manager.py'},'function':'_get_fontconfig_fonts'};pol.font_calls=[]
pol.platform_policy={'platform_module':{'path':str(copy.resolve())}};pol.platform_call=child_policy.platform_callsite(copy)
pol.active=None;pol.receipts=[];pol.rejected=[];pol.probing=False;runs=[]
pol._run=lambda binding,command:(runs.append((binding,command)),'x86_64\n')[1]
mod=types.ModuleType('platform');mod.__file__=str(copy)
exec(compile(text,str(copy),'exec'),mod.__dict__)
saved=subprocess.check_output;subprocess.check_output=pol.check_output;sim={}
try:
    sim['platform_from_subprocess']=mod._Processor.from_subprocess();sim['runs']=list(runs)
    pol.probing=True
    try:subprocess.check_output(['uname','-p'],stderr=subprocess.DEVNULL,text=True);sim['wrong_caller_rejected']=False
    except RuntimeError:sim['wrong_caller_rejected']=True
    pol.probing=False;pol.active={'busy':True}
    try:mod._Processor.from_subprocess();sim['active_rejected']=False
    except RuntimeError:sim['active_rejected']=True
    pol.active=None
finally:subprocess.check_output=saved
sim['rejected']=pol.rejected
C['2b_local_match_simulation']={'pass':sim['platform_from_subprocess']=='x86_64' and runs==[('platform',['uname','-p'])]
    and sim['wrong_caller_rejected'] and sim['active_rejected'] and len(pol.rejected)==2 and pol.rejected[0].get('probe') is True
    and 'probe' not in pol.rejected[1],'note':'local Python '+sys.version.split()[0]+'; match logic only, _run stubbed, no Linux guard claim','result':sim}

# 3. Exact comparator selftest equals D's local result.
import exact_inputs
st=exact_inputs.selftest();dloc=json.loads((D49/'LOCAL_SELFTEST.json').read_text())
C['3_exact_selftest']={'pass':json.loads(json.dumps(st))==dloc,'result_status':st.get('status') if isinstance(st,dict) else None,'d49_local_sha256':sha(D49/'LOCAL_SELFTEST.json')}

# 4. C bytes unchanged; FILES.json matches actual package; unchanged files match d49.
dfiles=json.loads((D49/'package/FILES.json').read_text());files=json.loads((PKG/'FILES.json').read_text())
actual={p.relative_to(PKG).as_posix():sha(p) for p in PKG.rglob('*') if p.is_file() and p.name!='FILES.json'}
cnames=[n for n in dfiles if n.startswith('C/')]
frozen=['exact_inputs.py','native_memory.py','pairs.json','autobot_read_config.json','wayformer_read_config.json','font_policy.json']
C['4_hashes']={'pass':all(actual.get(n)==dfiles[n] for n in cnames) and sorted(n for n in actual if n.startswith('C/'))==sorted(cnames)
    and files==actual and all(actual[n]==dfiles[n] for n in frozen),
    'C_equal_d49':{n:actual.get(n)==dfiles[n] for n in cnames},'files_json_equals_actual':files==actual,
    'frozen_equal_d49':{n:actual[n]==dfiles[n] for n in frozen},
    'changed_vs_d49':sorted(n for n in actual if dfiles.get(n)!=actual[n])}
out['status']='PASS' if all(v['pass'] for v in C.values()) else 'FAIL_STOP'
out['linux_guard_claim']='NOT TESTED LOCALLY: no POSIX fork_exec on Windows; tested only by server probes P1-P4 and compatibility phase'
out['local_ns']=time.time_ns()
(HERE/'LOCAL_CHECKS.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'status':out['status'],**{k:v['pass'] for k,v in C.items()}}))
raise SystemExit(0 if out['status']=='PASS' else 2)
