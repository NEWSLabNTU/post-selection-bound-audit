"""Bound local suite, outputs and actual OS exits retained. No server commands."""
import hashlib,json,os,subprocess,sys,time
from pathlib import Path
O=Path(__file__).resolve().parent
R=Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
suffix=sys.argv[1] if len(sys.argv)>1 else ''
assert suffix in ('','_02')
out=O/('suite_02' if suffix else 'suite_01');out.mkdir(exist_ok=False)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,d):
    with p.open('x',encoding='utf-8') as f:json.dump(d,f,ensure_ascii=False,indent=2)
def hashes():return {str(p.relative_to(O)):sha(p) for sub in ('code','tests') for p in sorted((O/sub).glob('*.py'))}
before=hashes();put(out/'BEFORE_SHA256.json',before)
env=dict(os.environ,D_GLUE_RESEARCH_ROOT=str(R),D_GLUE_DELIVERY_ROOT=str(R/'task_D_batch6_recovery_glue_v0_4/delivery_final'),D_TEST_SUFFIX=suffix,PYTHONDONTWRITEBYTECODE='1')
commands=[['tests/production_cases.py'],['tests/run_cases.py','--run-name','original_27'+suffix],['tests/run_legacy_cases.py'],
 ['tests/regular_original_cases.py','--output',str(O/'test_results'/('regular_14'+suffix)),'--shared',str(R/'task_E_batch6_readonly_scene_reuse_v0_1/code/reservation_semantics_v1.py')]]
rows=[]
for i,cmd in enumerate(commands):
    argv=[sys.executable,'-B',str(O/cmd[0]),*cmd[1:]];start=time.time_ns()
    with (out/(str(i)+'.stdout')).open('xb') as so,(out/(str(i)+'.stderr')).open('xb') as se:
        p=subprocess.run(argv,env=env,cwd=O,stdin=subprocess.DEVNULL,stdout=so,stderr=se)
    x={'argv':argv,'exit_code':p.returncode,'start_ns':start,'finish_ns':time.time_ns()};rows.append(x);put(out/(str(i)+'.PROCESS.json'),x);print(json.dumps(x),flush=True)
after=hashes();put(out/'AFTER_SHA256.json',after)
result={'commands':rows,'implementation_unchanged_during_suite':before==after,'source_hashes':after,'production_operations':0,'all_commands_exit0':all(x['exit_code']==0 for x in rows)}
put(out/'RESULT.json',result)
raise SystemExit(0 if result['all_commands_exit0'] and before==after else 1)
