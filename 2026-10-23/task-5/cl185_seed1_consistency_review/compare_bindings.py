import json, pathlib, difflib, hashlib
from audit_local import BASE, OUT, read
NAMES=[
'cl107_formal_v3/evidence/formal/attempt_01/PAYLOAD.json',
'cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json',
'cl129_seed3_launch_241/formal_241_seed3/out/formal-s20261008-v1/job_payload.00000000_02_00.0.json']
payloads=[json.loads(read(n)) for n in NAMES]
payloads[0]=payloads[0]['payload_fields']
print('Payload shapes:', [(n,list(p)) for n,p in zip(NAMES,payloads)])
config1='cl107_formal_v3/evidence/formal/status_read_07/attempt_01/files/d0fb4bcebd93d11d_formal-s20261006-v3.json'
def resolve(p):
    c={k:v['value'] for k,v in p['template']['fields'].items()}
    c.update(p['common'])
    r=p['runs'][0]
    c.update(run_identity=r['id'],output_dir=p['write_domain']+'/'+r['id'],accelerator=r['accelerator'],devices=r['devices'],required_process_env=r['env'],budget_reservation_bytes=r['reservation'],train_batch_size=p['batch'],controlled_stop={'control_path':r['control_path']},train_roots=[{k:x[k] for k in ('root_id','artifact_sha256','train_data_path','h5_dir','h_count')}|{'max_data_num':None,'starting_frame':0} for x in p['roots']])
    # The following three binding objects are generated at launch; keep explicit provenance markers, not invented hashes.
    for name in ('formal_run_application','frozen_h_manifest','frozen_root_record'):
        c[name]={'launch_generated_in':p['deploy_dir']+'/frozen/'}
    return c
configs=[{k:v['value'] for k,v in json.loads(read(config1))['fields'].items()}]+[resolve(p) for p in payloads[1:]]
out={'payloads':NAMES,'config_common':{},'config_differences':{}}
for key in sorted(set().union(*(set(c) for c in configs))):
    vals=[c.get(key,'__ABSENT__') for c in configs]
    out['config_common' if vals[0]==vals[1]==vals[2] else 'config_differences'][key]=vals[0] if vals[0]==vals[1]==vals[2] else vals
(OUT/'BINDING_COMPARISON.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('COMMON KEYS',list(out['config_common']))
print('DIFFERENT KEYS',list(out['config_differences']))
for k,v in out['config_common'].items():
    if k not in ('bound_source_sha256','train_data_path','roots','environment_allowlist','frozen_h_manifest','frozen_root_record','entry_code_sha256'):
        print('COMMON',k,json.dumps(v,ensure_ascii=False))
print('SOURCE BINDINGS count',len(configs[0]['bound_source_sha256']),'equal',configs[0]['bound_source_sha256']==configs[1]['bound_source_sha256']==configs[2]['bound_source_sha256'])
roots=['cl98_server_test_d0_tools/cl99_formal/rev10/src','cl117_port_entry/rev11/src','cl123_seed2_139_prep/rev12/src']
src=[{p.name:read(p.relative_to(BASE).as_posix()) for p in sorted((BASE/r).glob('*.py'))} for r in roots]
hunks=[]
for a,b in [(0,1),(1,2)]:
    for name in sorted(set(src[a])|set(src[b])):
        x,y=src[a].get(name,''),src[b].get(name,'')
        if x==y: continue
        diff=''.join(difflib.unified_diff(x.splitlines(True),y.splitlines(True),roots[a]+'/'+name,roots[b]+'/'+name,n=3))
        hunks.append(diff)
        print('DIFF',a+10,b+10,name,'hunks',sum(l.startswith('@@') for l in diff.splitlines()))
(OUT/'ENTRY_DIFFS.diff').write_text('\n'.join(hunks),encoding='utf-8')
checks=[]
for c,r in zip(configs,roots[:2]+[roots[1]]):
    for name,sha in c.get('entry_code_sha256',{}).items():
        p=BASE/r/pathlib.Path(name).name
        got=hashlib.sha256(p.read_bytes()).hexdigest()
        checks.append({'path':p.relative_to(BASE).as_posix(),'expected':sha,'actual':got,'ok':sha==got})
(OUT/'ENTRY_BINDING_CHECKS.json').write_text(json.dumps(checks,indent=2)+'\n',encoding='utf-8')
print('entry binding checks',len(checks),'all',all(c['ok'] for c in checks))
