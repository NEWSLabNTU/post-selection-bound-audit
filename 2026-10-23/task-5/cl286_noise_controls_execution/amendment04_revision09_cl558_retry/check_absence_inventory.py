"""List every P2 exclusive-write family and fresh fixture root before its sole run.

Concrete output names are checked individually. Counter/UUID names are listed
as patterns and checked for matches; descendants of absent fixture roots are
absent by containment. These are pre-run facts, not guarantees against races.
The production loops and scientific assertions remain byte-identical.
"""
from pathlib import Path
import ast,base64,datetime,hashlib,json,subprocess
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):
    with (R/n).open('x',encoding='utf-8') as f:json.dump(v,f,ensure_ascii=False,indent=2)
localroot=B/'p2c558_01';remoteroot='/home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01'
names=['p2_cl558.before.json','p2_cl558.after.json','p2_r1_build_metadata.json','p2_r1_native.before.json','p2_r1_native.after.json','p2_r1_native_calls.json','p2_r1_log_through47.bin','P2_R1_RESULT.json']
for label in ['p2_r1_nvidia','p2_r1_build','p2_r1_native']:
    names += [label+s for s in ['.argv.json','.stdout.txt','.stderr.txt','.exit.json']]
for label in ['p2_check','p2_collection','p3_check','p3_collection','p5_check','p6_query','p7_check']:
    names += [label+'.supervisor'+s for s in ['.before.json','.stdout.txt','.stderr.txt','.after.json']]
names += ['pipeline.before.json','pipeline.after.json','pipeline.events.jsonl','pipeline.STOP.json','pipeline.PASSED.json']
local=[dict(path=str(R/n),exists=(R/n).exists(),is_symlink=(R/n).is_symlink()) for n in names]
for p in [localroot,localroot/'task',localroot/'task/truth_run_01',localroot/'negative_connections',localroot/'negative1',localroot/'negative2',localroot/'cl149_seed2_usability_gate',B/'p3c540_01']:
    local.append(dict(path=str(p),exists=p.exists(),is_symlink=p.is_symlink()))
patterns=[dict(parent=str(R),pattern='p2_r1_snapshot_*.json',matches=[str(p) for p in R.glob('p2_r1_snapshot_*.json')])]
remote=[remoteroot]
create_sites=[];members={}
for filename in ['run_p2_cl558.py','p2_r1_native_driver.py','p2_r1_upload_and_build.py','run_saved_local.py']:
    source=(C/filename).read_text(encoding='utf-8');tree=ast.parse(source)
    for node in ast.walk(tree):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr in ('open','mkdir','write_bytes','write_text'):
            create_sites.append(dict(source=filename,line=node.lineno,expression=ast.get_source_segment(source,node)))
    if filename=='p2_r1_upload_and_build.py':
        members=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='MEMBERS' for t in n.targets)))
        for name,item in members.items():
            remote.append(remoteroot+'/'+name)
            if name.endswith('.py'):
                code=base64.b64decode(item['body']).decode('utf-8');tree2=ast.parse(code)
                for node in ast.walk(tree2):
                    if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr in ('open','mkdir','write_bytes','write_text','save_new','write_json','atomic_record','durable_local_record'):
                        create_sites.append(dict(source=filename+':'+name,line=node.lineno,expression=ast.get_source_segment(code,node)))
remote_extra=['inputs','amendment04','amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','fixture_bindings.json','BUILT.json','truth_run_01','.cl286_startup/truth_run_01','fixture_observations.jsonl','inputs/events.txt','cl131_post_seed2_tools/tools','cl152_seed2_oracle_descriptives/cl152_desc.py','cl167_seed3_scoring_and_descriptives/cl167_wrap.py','cl162_policy_pipeline_code/code/inputs/stat_inference.py','cl100_f3_scorer','stageB/code/cl286_forward.py']
remote += [remoteroot+'/'+p for p in remote_extra]
remote += ['/home/thsxw/cl131/cl286_noise_controls_execution/'+n for n in ['cl540_p3_01','cl540_p5_01','cl540_p7_01']]
families=[
dict(root=str(localroot),paths=['task/amendment04/<validated archive members>','task/CODE_FREEZE_CL286_AMENDMENT_04.md','task/REPORT_CL286.md','cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md','cl149_seed2_usability_gate/.DEV_TRUTH_ACCESS_LOG.md.pending/<number>.json','task/truth_run_01/<production controller records>','task/truth_run_01/connections/<counter>_<label>/<label>.stdout.txt','task/truth_run_01/connections/<counter>_<label>/<label>.stderr.txt','task/truth_run_01/connections/<counter>_<label>/<label>.exit.json','task/truth_run_01/<role>.json','task/truth_run_01/<stem>.ack_confirmed.json','negative1/log.md','negative2/log.md','negative2/locked.json','negative2/lock.stdout.txt','negative2/lock.stderr.txt','**/.<name>.<uuid>.tmp'],proof='root lstat absent; all concrete descendants necessarily absent'),
dict(root=remoteroot,paths=['<all embedded MEMBERS listed individually>','inputs/<make_inputs synthetic files>','amendment04/<package files>','truth_run_01/journal/<sequence>_<role>.receipt.json','truth_run_01/journal/<sequence>_<role>.ack.json','truth_run_01/<role>.*.json','truth_run_01/<production reports and transport records>','.cl286_startup/truth_run_01/<request and identity>','**/.<name>.<uuid>.tmp'],proof='remote root lstat absent; source sites enumerate dynamic expressions')]
save('P2_CREATION_INVENTORY_PLAN.json',dict(at=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),local=local,patterns=patterns,remote_paths=sorted(set(remote)),dynamic_families=families,creation_sites=create_sites,scope=__doc__))
assert all(not x['exists'] and not x['is_symlink'] for x in local) and not any(x['matches'] for x in patterns),'local target exists; stop without run'
ssh=[r'C:\Windows\System32\OpenSSH\ssh.exe','-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=30','thsxw@10.4.42.241'];py='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
# stdin carries the saved program followed by a literal JSON data assignment;
# the program is saved before submission, no audit expression is created inline.
query=(C/'remote_absence_inventory.py').read_text(encoding='utf-8')
data=json.dumps(dict(paths=sorted(set(remote))))
query=query.replace('request=json.load(sys.stdin);rows=[]','request=json.loads('+repr(data)+');rows=[]')
q=C/'remote_absence_inventory_bound.py'
with q.open('x',encoding='utf-8',newline='\n') as f:f.write(query)
before={str(p):sha(p) for p in (Path(__file__),q)}
save('absence_query.before.json',dict(scripts=before))
for label,cmd,body in [('absence_nvidia','nvidia-smi',None),('absence_remote','nice -n 19 ionice -c2 -n7 '+py+' -B -',q.read_bytes())]:
    save(label+'.argv.json',dict(argv=ssh+[cmd],input_sha256=None if body is None else hashlib.sha256(body).hexdigest()))
    with (R/(label+'.stdout.txt')).open('xb') as out,(R/(label+'.stderr.txt')).open('xb') as err:
        done=subprocess.run(ssh+[cmd],input=body,stdout=out,stderr=err,timeout=90)
    save(label+'.exit.json',dict(rc=done.returncode));assert done.returncode==0,(label,done.returncode)
rows=json.loads((R/'absence_remote.stdout.txt').read_bytes())
save('P2_CREATION_INVENTORY_RESULT.json',dict(local=local,patterns=patterns,remote=rows,local_absent=all(not x['exists'] and not x['is_symlink'] for x in local),remote_absent=all(not x['exists'] for x in rows['paths']),dynamic_families=families,plan_sha256=sha(R/'P2_CREATION_INVENTORY_PLAN.json')))
after={p:sha(Path(p)) for p in before};save('absence_query.after.json',dict(scripts=after,unchanged=before==after));assert before==after
assert all(not x['exists'] for x in rows['paths']),'remote target exists; stop without run'
print(json.dumps(dict(passed=True,local_paths=len(local),remote_paths=len(rows['paths']),creation_sites=len(create_sites),dynamic_patterns=len(patterns)+len(families))))
