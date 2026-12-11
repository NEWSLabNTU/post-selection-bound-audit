import ast, base64, hashlib, importlib.util, json, re, subprocess, sys
from pathlib import Path
T=Path(__file__).resolve().parents[2]
E=T/'cl829_mtr_formal_training_entry/exec'
B=E/'prepared_gpu_boundary_v3'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
report=E/'DELIVERY_CL829_GPU_BOUNDARY_V3.md'
assert sha(report)=='e7ad014337157ff09c18af418fbebe51c5b155ac8926d88e4dee1e8a7e2bfdd3'
for document in [report,E/'GPU_BOUNDARY_V3_ACCEPTANCE_CL829.md']:
    rows=re.findall(r'^C\d+ \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$',document.read_text(encoding='utf-8'),re.M)
    for path,digest in rows: assert sha(T/path.replace('\\','/'))==digest,path
    print('DIRECT_BINDINGS',document.name,len(rows),'PASS')
manifest=json.loads((B/'manifest.json').read_bytes())
for path,digest in manifest.items(): assert sha(B/path)==digest,path
packet=json.loads((B/'packet.json').read_bytes())
for path,item in packet['files'].items():
    raw=base64.b64decode(item['base64'],validate=True)
    assert hashlib.sha256(raw).hexdigest()==item['sha256'] and raw==(B/path).read_bytes()
parsed=ast.parse((B/'candidate_remote_program.py').read_text(encoding='utf-8'))
call=parsed.body[-1].value
assert ast.literal_eval(call.args[1])==(B/'gpu_boundary_v2_layout.py').read_text(encoding='utf-8')
assert json.loads(ast.literal_eval(call.args[0].args[0]))==packet
assert (B/'candidate_remote_program.py').read_bytes().startswith((E/'gpu_boundary_v2_target.py').read_bytes())
assert (B/'config.json').read_bytes()==(E/'prepared_gpu_boundary_v2_r2/config.json').read_bytes()
old=json.loads((E/'prepared_gpu_boundary_v2_r2/candidate_inner_argv.json').read_bytes())
new=json.loads((B/'candidate_inner_argv.json').read_bytes())
changes=[(a,b) for a,b in zip(old,new) if a!=b]
assert len(old)==len(new) and len(changes)==1 and changes[0][1].startswith('trace=')
print('BUNDLE_CONFIG_REQUEST PASS files',len(manifest),'only_argv_delta',changes)
result=subprocess.run([sys.executable,'-B',str(E/'check_gpu_boundary_v3_local.py')],capture_output=True,text=True,encoding='utf-8')
print(result.stdout,end='');print(result.stderr,end='')
assert result.returncode==0
sys.path.insert(0,str(B))
spec=importlib.util.spec_from_file_location('review_v3',B/'audit_gpu_boundary_v3.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
p='/dev/shm/review-concurrent'
create=f'openat(AT_FDCWD, "{p}", O_RDWR|O_CREAT|O_EXCL, 0600) = 5<{p}>'
remove=f'unlink("{p}") = 0'
mapped=f'mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_SHARED, 5<{p} (deleted)>, 0) = 0x70000000'
start='execve("/usr/bin/python", ["python"], 0x0) = 0';end='+++ exited with 0 +++'
normal=[(1,start),(1,create),(1,f'ftruncate(5<{p}>, 4096) = 0'),(1,remove),(1,'clone(flags=CLONE_FILES|SIGCHLD) = 2'),(2,mapped),(2,end),(1,end)]
interleaved=normal[:4]+[(1,'clone(flags=CLONE_FILES|SIGCHLD <unfinished ...>'),(2,mapped),(1,'<... clone resumed>) = 2'),(2,end),(1,end)]
def check(name,rows):
    trace='\n'.join(f'{pid} 1700000000.{i:06d} {row}' for i,(pid,row) in enumerate(rows))
    r=module.audit(trace)
    print('CONCURRENCY_CASE',name,json.dumps({'trace':trace,'errors':r['errors'],'parent_of':r['parent_of'],'exits':r['exits']},sort_keys=True))
    return r
assert not check('clone_return_before_child',normal)['errors']
assert check('child_before_clone_return',interleaved)['errors']
print('REVIEW_COMPLETE original_42_and_2_controls_pass concurrency_false_refusal_reproduced no_remote_execution')
