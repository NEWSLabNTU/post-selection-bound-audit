import json,hashlib
from audit_local import BASE,OUT,read
table=json.loads(read('cl107_formal_v3/EQUIVALENCE_TABLE.json'))
p1=json.loads(read('cl107_formal_v3/evidence/formal/attempt_01/PAYLOAD.json'))['payload_fields']
p2=json.loads(read('cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json'))
p3=json.loads(read('cl129_seed3_launch_241/formal_241_seed3/out/formal-s20261008-v1/job_payload.00000000_02_00.0.json'))
expected=read('cl125_transfer_139_to_241/tool/expected_h5.sha256')
catalog={line.split(maxsplit=1)[1].strip().lstrip('*'):line.split()[0] for line in expected.splitlines() if line.strip()}
v139=read('cl123_seed2_139_prep/evidence/verify_139.txt')
v241=read('cl125_transfer_139_to_241/evidence/verify_241.txt')
rows=[]
for i,r in enumerate(table['roots']):
    rid=r['root_id']
    evidence=[]
    for kind in ('done','verify'):
        e=r['evidence'][kind]
        read(e['path'])
        actual=hashlib.sha256((BASE/e['path']).read_bytes()).hexdigest()
        evidence.append({'path':e['path'],'sha_matches_table':actual==e['sha256']})
    selected=[p['roots'][i] for p in (p1,p2,p3)]
    matches={field:all(s[field]==r[source] for s in selected) for field,source in [('root_id','root_id'),('artifact_sha256','new_h5_sha256'),('file_list_sha256','new_file_list_sha256'),('h_count','h_count')]}
    keys=[(rid+'/'+name,sha) for name,sha in [('0.h5',r['new_h5_sha256']),('file_list.pkl',r['new_file_list_sha256'])]]
    rows.append({'root_id':rid,'n':r['h_count'],'old_h5':r['old_h5_sha256'],'new_h5':r['new_h5_sha256'],'new_file_list':r['new_file_list_sha256'],'three_launch_bindings_match':matches,'transfer_catalog_match':all(catalog.get(k)==s for k,s in keys),'verify_139_241_ok':all(k+': OK' in v139 and k+': OK' in v241 for k,s in keys),'equivalence_pass':r['verify_passed'] and r['verify_problem_count']==0,'evidence':evidence})
result={'rows':rows,'verify_139_241_identical':v139==v241,'verify_lines':len(v241.splitlines()),'sum_n':sum(r['n'] for r in rows)}
(OUT/'DATA_BINDING_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print('sum',result['sum_n'],'verify identical',v139==v241,'lines',result['verify_lines'])
for r in rows: print(r['root_id'],r['three_launch_bindings_match'],r['transfer_catalog_match'],r['verify_139_241_ok'],all(e['sha_matches_table'] for e in r['evidence']))
