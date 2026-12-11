"""CL565: build checks/s19_rehearse_env_query_v2.py from checks/s18_rehearse_env_query_v1.py: start r4 in place of start r3.
Every item and expectation unchanged (the r2 negative case stays on r2)."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / 'checks/s18_rehearse_env_query_v1.py').read_text(encoding='utf-8')
for a, b in [
    ("for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r3.sh'):",
     "for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r4.sh'):"),
    ("item('after start r3, mode daemon: judge passes'", "item('after start r4, mode daemon: judge passes'"),
    ('usage (through checks/s14_ns_run_v2.sh): s18_rehearse_env_query_v1.py', 'usage (through checks/s14_ns_run_v2.sh): s19_rehearse_env_query_v2.py (v2: start r4)'),
]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
compile(t, 'checks/s19_rehearse_env_query_v2.py', 'exec')
with open(H / 'checks/s19_rehearse_env_query_v2.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('GENERATED %s checks/s19_rehearse_env_query_v2.py' % hashlib.sha256(t.encode('utf-8')).hexdigest())
