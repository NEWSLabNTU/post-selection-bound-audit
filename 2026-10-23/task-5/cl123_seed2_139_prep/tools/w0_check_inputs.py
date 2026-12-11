"""CL123 W0: verify every bound input SHA-256 and the 283 entries of the CL117 delivery manifest.  Read-only; prints one JSON document.
  python -B tools/w0_check_inputs.py > evidence/w0_inputs.json"""
import hashlib
import json
import os
import sys

T5 = r'D:\Codex\2026-10-23\task-5'
BOUND = {
    r'cl123_seed2_139_prep\PROMPT_CL123_seed2_139_prep.md': '50583f098ed17ceef5a03b4080523cb8fcd6c7617fb967e93b054501aeffd85a',
    r'cl123_seed2_139_prep\RULINGS_2026-11-10_0946_seed1_stays.md': '23be9da972cf6d79a516219c2d644103aaaf3d6fec87b2ad762960af76e05a9b',
    r'cl123_seed2_139_prep\sandbox_tool\sandbox_ssh.py': '08732c4b995fd06791199570d1cd726df3f0ef6c9ce57bc45c9867dc03e7bc9a',
    r'cl117_port_entry\DELIVERY_MANIFEST_CL117.sha256': 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464',
    r'cl107_formal_v3\evidence\formal\attempt_01\PAYLOAD.json': 'e222075394798db547fcc7301914707e7dce61118f5cd9d7c99dc925828601af',
    r'cl118_transfer_243_to_139\tool\expected_h5.sha256': '5c3b7347f79ea67460312e352522546d30c3f7d58bfe99a4ad9999e7236857db',
    r'cl118_transfer_243_to_139\tool\status_139.sh': 'd09d273f691a774885b9df0a6d02e3dde88db62b58d21168f1227db6a2f748c0',
    r'cl119_readbench\tool\bench_241.sh': 'd7814e695e6f5d6045b3c5cd04c73a89d3360c62f161f2be9c647e394ddfa11e',
    r'cl119_readbench\REPORT_CL119.md': '564cf736c798943fbc7c685eeba4d81cbe510fa2b5aac2e447af7d34ce7abb84',
    r'cl121_trainspeed_241\tool\speed_241.sh': 'c6d3eee1eebcd2311b1105e975c2006a9311380de91c66ec535b3456936dd16e',
    r'cl121_trainspeed_241\REPORT_CL121.md': '6cd951c48b74c9819439ab077b56c7d90904780ad47097292a458ec13db08fd4',
}
# prefixes the PROMPT quotes for files inside the CL117 manifest
CL117_PREFIX = {
    'make_payload_rev11.py': '82d8ee68', 'p_seg_241.json': 'cd2753b0', 'formal_template_rev11.json': '41aa785d', 'compare_seg.py': '49b88ea9',
    'sandbox/diag_init.py': '76178c94', 'sandbox/seg_tool.py': '8d46b502', 'sandbox/make_sandbox_scripts.py': 'c19bb2c5',
    'REPORT_CL117.md': 'ec250405', 'DECISIONS.md': '09b020e1',
}
# read-only references named without SHA: record their SHA for the audit
UNBOUND = [r'cl98_server_test_d0_tools\cl99_formal\job_formal.py', r'cl98_server_test_d0_tools\cl99_formal\run_formal.py',
           r'cl98_server_test_d0_tools\cl99_formal\remote_formal_start.py', r'cl98_server_test_d0_tools\cl99_formal\stdin_formal.py',
           r'cl98_server_test_d0_tools\cl99_formal\run_formal_status.py', r'cl109_ruling_audit\RULING_CONSISTENCY_TABLE.md',
           r'cl110_order_review\response_01\response.md']


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def main():
    out = {'bound': [], 'cl117_manifest': {}, 'cl117_prefix': [], 'unbound_reference': []}
    for rel, want in BOUND.items():
        p = os.path.join(T5, rel)
        got = sha_file(p) if os.path.exists(p) else None
        out['bound'].append({'path': rel, 'want': want, 'got': got, 'ok': got == want})
    base = os.path.join(T5, 'cl117_port_entry')
    rows = open(os.path.join(base, 'DELIVERY_MANIFEST_CL117.sha256'), encoding='utf-8').read().splitlines()
    bad, n, table = [], 0, {}
    for row in rows:
        if not row.strip():
            continue
        want, name = row.split(' ', 1)
        name = name.lstrip('*')
        n += 1
        p = os.path.join(base, name.replace('/', os.sep))
        got = sha_file(p) if os.path.exists(p) else None
        table[name.replace('\\', '/')] = got
        if got != want:
            bad.append({'name': name, 'want': want, 'got': got})
    out['cl117_manifest'] = {'entries': n, 'mismatch': bad, 'ok': n == 283 and not bad}
    for name, prefix in CL117_PREFIX.items():
        got = table.get(name)
        out['cl117_prefix'].append({'name': name, 'prefix': prefix, 'got': got, 'in_manifest': name in table, 'ok': bool(got) and got.startswith(prefix)})
    rev11 = sorted(k for k in table if k.startswith('rev11/src/'))
    out['cl117_rev11_src_files_in_manifest'] = rev11
    disk = []
    for dp, dn, fn in os.walk(os.path.join(base, 'rev11', 'src')):
        for f in fn:
            disk.append(os.path.relpath(os.path.join(dp, f), base).replace('\\', '/'))
    out['cl117_rev11_src_on_disk_not_in_manifest'] = sorted(set(disk) - set(rev11))
    for group in ('sandbox/scripts_a01/', 'evidence/seed1_steps/', 'evidence/seg241_a01/'):
        out.setdefault('cl117_groups', {})[group] = sorted(k for k in table if k.startswith(group))
    for rel in UNBOUND:
        p = os.path.join(T5, rel)
        out['unbound_reference'].append({'path': rel, 'sha256': sha_file(p) if os.path.exists(p) else None})
    out['all_bound_ok'] = all(r['ok'] for r in out['bound']) and out['cl117_manifest']['ok'] and all(r['ok'] for r in out['cl117_prefix'])
    json.dump(out, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == '__main__':
    main()
