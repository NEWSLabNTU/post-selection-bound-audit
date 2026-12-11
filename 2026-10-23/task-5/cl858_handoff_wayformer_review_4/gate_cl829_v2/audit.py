import ast, hashlib, json, re, runpy, sys
from pathlib import Path
T = Path(__file__).resolve().parents[2]
E = T / 'cl829_mtr_formal_training_entry/exec'
R = E / 'records'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return p.read_text(encoding='utf-8-sig')
def record(p): return json.loads(read(p).split(' ', 1)[1])
assert sha(E/'DELIVERY_CL829_CPU_RECOVERY_GPU_BOUNDARY_V2.md') == '0363cebc7c811c0fcc74732915feb545ea74e9e6467c4f287450734d655f7c7b'
for name in ['DELIVERY_CL829_CPU_RECOVERY_GPU_BOUNDARY_V2.md','DELIVERY_CL829_GPU_BOUNDARY_V2.md','DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md','DELIVERY_CL829_NUPLAN_CPU_CLUSTER.md','CPU_RECOVERY_ACCEPTANCE_PLAN_CL829.md']:
    rows = re.findall(r'^C\d+ \| sha \| T5\\(.+?) \| ([0-9a-f]{64})$',read(E/name),re.M)
    for path,digest in rows: assert sha(T/path.replace('\\','/')) == digest,(name,path)
    print('BINDINGS',name,len(rows),'PASS')
for host,count in [('241',486484),('243',705832)]:
    results={}
    for stage in ['extract','fit_a','fit_b','compare']:
        tag='cluster_'+stage+'_v1'
        v=record(R/f'cpu_recovery_{host}_{tag}_verify.txt')
        folder=R/f'cpu_job_{host}_{tag}'
        log=folder/f'ssh_log/0001_10.4.42.{host}'
        meta=json.loads(read(log/'meta.json'))
        assert meta['rc']==0
        for f,k in [('request.txt','request_sha256'),('stdout.txt','stdout_sha256'),('stderr.txt','stderr_sha256')]:
            actual = hashlib.sha256(read(log/f).encode()).hexdigest() if f=='request.txt' else sha(log/f)
            assert actual==meta[k],(host,stage,f)
        assert sha(folder/'request_source.sh')==meta['request_sha256']
        assert sha(folder/'program.py')==v['program_sha256']
        assert meta['request_sha256']==v['request_sha256'] and meta['stdout_sha256']==v['stdout_sha256']
        program=ast.parse(read(folder/'program.py'))
        for node in program.body:
            if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='expected' for t in node.targets):
                for f,d in ast.literal_eval(node.value).items(): assert sha(E/f)==d
        out=read(log/'stdout.txt')
        end=[json.loads(x.split(' ',1)[1]) for x in out.splitlines() if x.startswith('DURABLE_CPU_JOB_EXIT ')]
        assert len(end)==1 and end[0]['exit_code']==0 and end[0]['pid']==v['pid'] and end[0]['program_sha256']==v['program_sha256']
        key,prefix={'extract':('endpoint','CLUSTER_ENDPOINTS_COMPLETE '),'fit_a':('fit','CLUSTER_FIT_COMPLETE '),'fit_b':('fit','CLUSTER_FIT_COMPLETE '),'compare':('comparison','CLUSTER_PAIR_COMPARISON ')}[stage]
        values=[json.loads(x[len(prefix):]) for x in out.splitlines() if x.startswith(prefix)]
        assert values==[v[key]]
        results[stage]=v
    endpoint=results['extract']['endpoint']; a=results['fit_a']['fit']; b=results['fit_b']['fit']; c=results['compare']['comparison']
    assert results['fit_a']['pid']!=results['fit_b']['pid']
    assert endpoint['vehicle_endpoints']==count and endpoint['shape']==[count,2]
    assert a==b and a['samples']==count and not a['random_state_explicit']
    assert a['points_sha256']==endpoint['points']['sha256'] and a['order_sha256']==endpoint['order_sha256']
    assert c['bitwise_equal'] and c['comparator_return_code']==0 and c['first_sha256']==c['second_sha256']==a['anchors_sha256']
    for k in ['original','fitted']:
        counts=a[k]['counts']; assert len(counts)==64 and sum(counts)==count
        assert sum(n*1000>=count for n in counts)==a[k]['selected_by_at_least_one_per_thousand']
    assert a['fitted_over_original_mean_distance']==a['fitted']['mean_nearest_distance_m']/a['original']['mean_nearest_distance_m']
    print('CPU_CHAIN',host,'PASS',count,'ratio',a['fitted_over_original_mean_distance'],'distinct_fit_pids',results['fit_a']['pid'],results['fit_b']['pid'])
folder=R/'cpu_job_241_womd_membership_full_v1'
log=folder/'ssh_log/0001_10.4.42.241'
v=record(R/'cpu_recovery_241_womd_membership_full_v1_verify.txt')
assert sha(folder/'program.py')==v['program_sha256'] and sha(log/'stdout.txt')==v['stdout_sha256']
rows=[json.loads(x) for x in read(log/'stdout.txt').splitlines() if x.startswith('{')]
roots=[x for x in rows if 'reference_only' in x]
assert len(roots)==100 and sum(x['reference'] for x in roots)==486484 and sum(x['mtr'] for x in roots)==486991 and sum(x['reference_only'] for x in roots)==0
assert rows[-1]==v['membership']
assert all(o['rows']==486484 and (o['reference_expected_sha256'] is None or o['reference_expected_sha256']==o['reference_replay_sha256']) for o in v['membership']['orders'].values())
print('WOMD_MEMBERSHIP PASS roots=100 reference=486484 extra=507 missing=0')
sys.path.insert(0,str(E)); sys.argv=[str(E/'check_gpu_boundary_v2_local.py'),str(E/'prepared_gpu_boundary_v2_r2')]
runpy.run_path(str(E/'check_gpu_boundary_v2_local.py'),run_name='review_local_cases')
from audit_gpu_boundary_v2 import audit
def case(name,lines):
    result=audit('\n'.join(f'1 1700000000.{i:06d} {line}' for i,line in enumerate(lines)))
    print('REVIEW_CASE',name,json.dumps(result,sort_keys=True))
    return result
p='/dev/shm/owned'
lines=['execve("/usr/bin/python", ["python"], 0x0) = 0',f'openat(AT_FDCWD, "{p}", O_RDWR|O_CREAT|O_EXCL, 0600) = 5<{p}>',f'ftruncate(5<{p}>, 4096) = 0',f'unlink("{p}") = 0',f'mmap(NULL, 4096, PROT_READ|PROT_WRITE, MAP_SHARED, 5<{p} (deleted)>, 0) = 0x70000000','+++ exited with 0 +++']
assert case('owned_unlinked_ipc_mapping_false_refusal',lines)['errors']
lines=['execve("/usr/bin/python", ["python"], 0x0) = 0','openat(AT_FDCWD, "/dev/nvidia1", O_RDWR) = 6</dev/nvidia1<char 195:1>>','fchmod(6</dev/nvidia1<char 195:1>>, 0666) = 0','+++ exited with 0 +++']
assert not case('device_permission_mutation_false_acceptance',lines)['errors']
print('AUDIT_COMPLETE CPU_receipts_verified GPU_21_reproduced two_additional_counterexamples_reproduced no_remote_execution')
