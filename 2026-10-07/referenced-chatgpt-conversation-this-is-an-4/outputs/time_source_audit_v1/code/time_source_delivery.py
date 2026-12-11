import json,pathlib,hashlib,ast,zipfile
o=pathlib.Path('outputs/time_source_audit_v1');s=o/'source'
specs=json.loads((s/'data_size_learning_curve_v1/teacher_manifest.json').read_text(encoding='utf-8'))['specs']
checks={model:{name:hashlib.sha256((s/model/name).read_bytes()).hexdigest()==fp for name,fp in spec['source_sha256'].items() if (s/model/name).exists()} for model,spec in specs.items()}
assert all(all(v.values()) for v in checks.values())
route={}
for m in ['SF','WF']:
 tree=ast.parse((s/m/'Wayformer/utils.py').read_text(encoding='utf-8'))
 node=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='get_neighbor_lanes_polygon')
 route[m]=sum(isinstance(n,ast.Name) and isinstance(n.ctx,ast.Load) and n.id=='route_roadblock_ids' for n in ast.walk(node))
assert route=={'SF':0,'WF':0}
(o/'SOURCE_CONTRACT_CHECKS.json').write_text(json.dumps(dict(frozen_native_source_hashes=checks,route_argument_Name_Load_count=route),indent=2),encoding='utf-8')
names=[p.name for p in o.iterdir() if p.is_file() and p.suffix in ['.md','.json','.csv']]
jobs=[dict(action='put',local=str(o/n),remote='/root/autodl-tmp/time_source_audit_v1/'+n) for n in names]
jobs += [dict(action='put',local='work/time_source_render.py',remote='/root/autodl-tmp/time_source_audit_v1/render_local_reports.py'),dict(action='put',local='work/time_source_remote_hash.py',remote='/root/autodl-tmp/time_source_audit_v1/report_hash.py'),dict(action='get',remote='/root/autodl-tmp/time_source_audit_v1/original_count_stdout.log',local=str(o/'original_count_stdout.log')),dict(action='exec',command='nice -n 19 /root/autodl-tmp/envs/confirmation/bin/python -B /root/autodl-tmp/time_source_audit_v1/report_hash.py'),dict(action='get',remote='/root/autodl-tmp/time_source_audit_v1/REPORT_HASHES.json',local=str(o/'REPORT_HASHES.json'))]
pathlib.Path('work/time_source_delivery_jobs.json').write_text(json.dumps(jobs,ensure_ascii=False),encoding='utf-8')
print('NATIVE_SOURCE_HASH_CHECK_PASS',route)
