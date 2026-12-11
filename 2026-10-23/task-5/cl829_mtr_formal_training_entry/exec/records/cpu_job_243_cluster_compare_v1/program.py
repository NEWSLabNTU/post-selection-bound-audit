import hashlib, json, sys
from pathlib import Path
stage = Path('/mnt/disk1/thsxw/mtr_formal_243/cluster_v1')
expected = {'reference_order.py': '6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee', 'build_membership.py': '05d7e7953f67e68d28e993f950fee272f5bfe1ddf2a839c69e827a45ef3ca665', 'cluster_intention_points.py': '643c93f5f9dd6b2e88ea318face47b9a01b5c992ecd9f41e6ed2e526a5f7cb72', 'extract_cluster_endpoints.py': '7a51b19ab8225ec051e94aebaf7d44e9653ebd2a36e544f90675c24764eff861', 'fit_cluster_from_endpoints.py': '8f585a5aebff7a3e443974596faf5f5170e486e74a9d8da996018f4c75713def', 'compare_cluster_outputs.py': 'b25b980e9c018ccc00ce18e9d14eda856357843161a2687c0bb5e86dff89f7a3'}
for name, digest in expected.items():
    if hashlib.sha256((stage / name).read_bytes()).hexdigest() != digest:
        raise ValueError('A staged clustering module changed')
spec = stage / 'cluster_input_spec.json'
if hashlib.sha256(spec.read_bytes()).hexdigest() != '210697360f0acaa177692965085784bfdbfc483539988b71870dcc700794a0d8':
    raise ValueError('Cluster input spec changed')
sys.path.insert(0, str(stage))
from compare_cluster_outputs import main
first, second = stage / 'intention_A.pkl', stage / 'intention_B.pkl'
sys.argv = ['compare_cluster_outputs.py', str(first), str(second)]
status = main()
receipt = {'bitwise_equal': status == 0, 'comparator_return_code': status,
           'explicit_random_state_pair': False,
           'first_sha256': hashlib.sha256(first.read_bytes()).hexdigest(),
           'second_sha256': hashlib.sha256(second.read_bytes()).hexdigest()}
with (stage / 'compare_receipt.json').open('x', encoding='utf-8') as handle:
    json.dump(receipt, handle, sort_keys=True, indent=2)
    handle.write(chr(10))
print('CLUSTER_PAIR_COMPARISON', json.dumps(receipt, sort_keys=True), flush=True)
