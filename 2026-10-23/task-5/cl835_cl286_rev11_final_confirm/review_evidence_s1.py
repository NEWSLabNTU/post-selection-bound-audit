"""Offline check using only the named synthetic witness, task and candidate trees."""
import json
import hashlib
from datetime import datetime
from verify_inputs import HERE, BASE, ROOT, REC, sha, read, check, tree, numbered
def load(p):
    return json.loads(read(p))
def tagged(p, tag):
    return [json.loads(s[len(tag)+1:]) for s in read(p).splitlines() if s.startswith(tag+' ')]
def digest(o):
    b=(json.dumps(o,sort_keys=True,ensure_ascii=False,allow_nan=False,indent=2)+'\n').encode()
    return hashlib.sha256(b).hexdigest()
s=HERE/'s1/SUPPLEMENT_CL835_S1_FINAL_DIFF.md'
sp='7edbff6ee0e967f7e27effffad33e50b1aeffc1c13aa7cf4320e29de444d9c31'
check('S1 digest',sha(s),sp)
receipt=read(s.with_name('CLAIMS_'+s.stem+'.txt')).splitlines()
check('S1 receipt',[receipt[1],receipt[-1]],['draft sha256 after fill: '+sp,'RESULT: PASS'])
check('effective diff',sha(tree(11).parent/'CANDIDATE_F3.diff'),'92f906e2adf97ffe9a6dc9f9b5e3550426ddb1dc1ec85c149d761bf607bd667d')
u=BASE/'cl827_unit_s1'
check('unit plan',sha(u/'pre_run_plan.json'),read(u/'pre_run_plan.sha256').split()[1])
for n,h in load(u/'pre_run_plan.json')['scripts'].items():
    check('unit pin '+n,sha(ROOT/n),h)
check('inherited cases',len(read(u/'old_checks.stdout').splitlines()),24)
check('unit returns',[read(u/(k+'_checks.rc')).strip() for k in ('old','new')],['0','0'])
mat=load(BASE/'cl827_matrix_s1/records/REGRESSION_SUMMARY.json')
check('matrix differing checks',[m['check'] for m in mat if m['observed']!=m['expected']],[])
print('matrix controls',[(m['check'],m['observed']) for m in mat if m['check'].endswith('/expected_failure')])
go=BASE/'c827_go'
root=BASE/'c827F3'
rec=root/'records'
pre=load(go/'BEFORE_RUN.json')
for n,h in pre['files'].items():
    check('F3 pre-run '+n,sha(go/n),h)
for name,p in [('hooks',go/'cl827_hooks.py'),('witness',go/'cl827_witness.py'),('harness',go/'p14_small_native_cl562.py'),('ctrl',tree(11)/'cl286_controller.py')]:
    numbered(name+'.txt',p)
a,=tagged(rec/'f3_witness_before.stdout.txt','F3_WITNESS')
b,=tagged(rec/'f3_witness_after.stdout.txt','F3_WITNESS')
first=a['first']; second=b['second']; e=a['receipt']; h=digest(e['payload'])
check('before plan precedes launch',datetime.fromisoformat(pre['at']) < datetime.fromisoformat(a['launch']['started']),True)
check('driver on A1',e['payload']['driver_sha256'],sha(tree(11)/'cl286_truth.py'))
check('gen1 terminal',[a['terminal']['generation'],a['terminal']['status'],'002_A2' in a['terminal']['error']],[1,'ack_timeout',True])
check('gen1 exited',[a['quiescence'][-1][x] for x in ('same','group','starter')],[False]*3)
check('same identity',all(all(record[k]==e[k] for k in ('run_id','mode','freeze_sha256','bindings_sha256')) for record in (a['launch'],a['terminal'],b['launch2'],b['terminal2'],first['identity'],second['identity'])),True)
check('distinct request',a['launch']['request']!=b['launch2']['request'],True)
check('completed recovery',[b['terminal2']['status'],b['terminal2']['generation'],b['replay']['generation'],b['replay']['run_id'],b['replay']['role']],['completed',2,2,e['run_id'],'A1'])
check('journal existing before calls',[first['existed_before'],second['existed_before']],[False,True])
check('A1 hashes', [e['payload_sha256'],a['actual_sha256'],b['actual_sha256'],first['received_sha256'],second['received_sha256'],first['published_sha256'],second['published_sha256']], [h]*7)
check('envelope stable',e==b['receipt'],True)
check('ack stable',first['acknowledged']==second['acknowledged'],True)
check('actual matches',a['actual']==b['actual']==e['payload'],True)
check('nonzero complete',[b['actual']['role'],b['actual']['status'],b['actual']['child_exitcode']],['A1','completed',1])
fault=load(rec/'CL822_RESULT.json')['fault']
child={k:v for k,v in e['payload'].items() if k!='child_exitcode'}
check('original reconstructed',digest(child),fault['original_sha256'])
check('child raw digest',digest(child),fault['disk_sha256'])
order=[f'A{i}' for i in range(1,4)]+[f'{r}{i}' for i in range(1,7) for r in ('B','C')]
check('spawn order',[r['role'] for r in b['spawn']],order)
session,=(root/'task/truth_run_01/controller_sessions').iterdir()
final=load(session/'remote_final_status.json')['receipts']
check('completed entries',[(v['receipt']['role'],v['receipt']['payload']['status']) for v in final],[(role,'completed') for role in order])
nums=[v['ack']['acknowledgement']['number'] for v in final]
check('numbered entries',nums,list(range(nums[0],nums[0]+15)))
comparison,=tagged(rec/'compare.stdout.txt','P14_COMPARISON')
check('crosses and scalar pairs',[comparison['crosses'],sum(x['actual']==x['expected'] and x['actual_bytes']==x['expected_bytes'] for x in tagged(rec/'cl822_check.stdout.txt','CL822_PAYLOAD'))],[6,15])
check('returned report',sha(session/'REPORT_CL286.md'),load(session/'publication.json')['sha256'])
check('published report',comparison['report_sha256'],load(session/'publication.json')['sha256'])
print('RESULT: PASS')
