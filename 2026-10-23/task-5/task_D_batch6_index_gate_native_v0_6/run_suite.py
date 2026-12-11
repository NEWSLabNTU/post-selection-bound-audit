"""One local suite against the same frozen candidate; raw exits are retained."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
H=Path(__file__).resolve().parent;name=sys.argv[1]
assert name.startswith('tests_suite_') and '/' not in name and '\\' not in name
out=H/name
if out.exists():raise RuntimeError('test output exists; do not overwrite')
out.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def frozen():
    paths=[*H.glob('*.py'),H/'CHAIN_PATHS.json',H/'LAUNCH_FILES.json',*H.joinpath('package').rglob('*')]
    return {p.relative_to(H).as_posix():sha(p) for p in paths if p.is_file()}
before=frozen();(out/'INPUT_SHA256.json').write_text(json.dumps(before,indent=2),encoding='utf-8')
processes=[]
for script in ('test_local.py','test_final.py','test_chain.py'):
    start=time.time_ns();argv=[sys.executable,'-B',str(H/script),name]
    with (out/(script+'.stdout')).open('xb') as so,(out/(script+'.stderr')).open('xb') as se:
        p=subprocess.run(argv,cwd=H,stdin=subprocess.DEVNULL,stdout=so,stderr=se)
    item={'script':script,'argv':argv,'exit_code':p.returncode,'start_ns':start,'finish_ns':time.time_ns()}
    processes.append(item);print(json.dumps(item),flush=True)
    (out/(script+'.PROCESS.json')).write_text(json.dumps(item,indent=2),encoding='utf-8')
after=frozen();same=before==after
result={'processes':processes,'same_final_implementation_and_package_before_after':same,
 'package_sha256':sha(H/'package/FILES.json'),'launch_sha256':sha(H/'LAUNCH_FILES.json'),
 'server_operations':0,'passed':same and all(x['exit_code']==0 for x in processes)}
(out/'RESULT.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result))
raise SystemExit(0 if result['passed'] else 1)
