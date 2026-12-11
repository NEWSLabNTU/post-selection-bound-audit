nvidia-smi || exit $?
python3 -I -B - <<'CL829_FD'

import hashlib, json, os
from pathlib import Path
task = Path('/home/thsxw/mtr_formal_241')
stage = task / 'jobs/cluster_extract_v1'
start = json.loads((stage / 'start.json').read_bytes())
expected_program = '7d0737708f2953e56bc46c50c436d67525f46413d3e9e134f4b00155365be6e4'
if start['host'] != '241' or start['tag'] != 'cluster_extract_v1' or start['program_sha256'] != expected_program:
    raise ValueError('The stored start receipt is not the WOMD extraction')
exit_file = stage / 'exit.json'
if exit_file.is_file():
    print('EXTRACT_SHARD', json.dumps({'exit': json.loads(exit_file.read_bytes())}))
else:
    proc = Path('/proc') / str(start['pid'])
    if proc.stat().st_uid != os.getuid():
        raise ValueError('PID is not owned by the account')
    argv = (proc / 'cmdline').read_bytes().split(b'\0')[:-1]
    expected = [b'/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', b'-I', b'-B', b'-']
    if argv != expected:
        raise ValueError('PID command does not match the launched CPU interpreter')
    spec_raw = (task / 'membership_build_v1/womd_membership_spec.json').read_bytes()
    if hashlib.sha256(spec_raw).hexdigest() != 'e9a83c20b12890c41e975c0da978ff328a5e725c40fa647fb1e78248a8daa163':
        raise ValueError('Membership specification changed')
    roots = {row['mtr']['h5_path']: (number, row['reference']['root_id'])
             for number, row in enumerate(json.loads(spec_raw)['roots'], 1)}
    found = []
    for entry in (proc / 'fd').iterdir():
        try:
            target = os.readlink(entry)
        except FileNotFoundError:
            continue
        if target in roots:
            found.append(roots[target])
    print('EXTRACT_SHARD', json.dumps({'pid': start['pid'], 'bound_train_h5_open': sorted(set(found)),
                                      'root_count': len(roots), 'snapshot_only': True}))

CL829_FD
