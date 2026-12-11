"""Build the Phase A upload payload from the completed relay and recorded probes."""
import hashlib
import json
import re
from pathlib import Path

from memory_envelope import shape_payload


HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parent
LOG142 = WORKSPACE / 'cl447_wayformer_train_h5_build/remote/ssh142_log'
LOG243 = WORKSPACE / 'cl131_post_seed2_tools/phase_b/ssh_log'
BUILD = WORKSPACE / 'cl680_cl678_mtr_pilot_build_exec'
DRIVERS = ('timing_windows.py', 'trial_data.py', 'trial_eval.py', 'trial_guard.py', 'trial_run.py',
           'trial_segment.sh', 'trial_stats.py', 'trial_train.py', 'finalize_trial_bindings.py')


def only_match(pattern, text):
    records = re.findall(pattern, text, flags=re.MULTILINE)
    if len(records) != 1:
        raise ValueError(f'expected one recorded match for {pattern}; observed {len(records)}')
    return records[0]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_ledger():
    ledger = HERE / 'relay_ledger_20261128.jsonl'
    raw = ledger.read_bytes()
    rows = [json.loads(line) for line in raw.splitlines() if line]
    if rows[-1]['event'] != 'transfer_verified':
        raise ValueError('relay ledger does not end with two whole verified files')
    build = json.loads((BUILD / 'fetched_r2/a/out/build_receipt.json').read_text(encoding='utf-8'))
    expected = {'0.h5': build['h5_sha256'], 'file_list.pkl': build['file_list_sha256']}
    observed = {row['name']: {'sha256': row['sha256'], 'bytes': row['bytes']}
                for row in rows if row['event'] == 'file_verified'}
    if {name: row['sha256'] for name, row in observed.items()} != expected:
        raise ValueError('final verified relay digests differ from the Stage A receipt')
    return observed, sha(raw)


def make_metadata(read_config):
    products, ledger = read_ledger()
    preflight = (LOG142 / '0044_10.2.15.142/stdout.txt').read_text(encoding='utf-8')
    followup = (LOG142 / '0045_10.2.15.142/stdout.txt').read_text(encoding='utf-8')
    return {
        'mig_uuid': only_match(r'MIG 7g\.40gb[^\n]*?UUID: (MIG-[^)]+)', preflight),
        'mig_total_mib': int(only_match(r'\b1MiB /\s*(40443)MiB', preflight)),
        'mtr_base_config_sha256': only_match(r'^SRC unitraj/configs/config\.yaml ([0-9a-f]{64})\s+-\s*$', preflight),
        'mtr_method_config_sha256': only_match(r'^SRC unitraj/configs/method/MTR\.yaml ([0-9a-f]{64})\s+-\s*$', preflight),
        'mtr_read_config_sha256': sha(read_config),
        'mtr_row_bytes': shape_payload(LOG243 / '3103_10.4.42.243/stdout.txt'),
        'memory': json.loads((HERE / 'memory_envelope_20261128.json').read_text(encoding='utf-8')),
        'wayformer_timing_path': only_match(r'^TIMING_PATH (\S+) BYTES \d+ INODE \d+$', followup),
        'relay_ledger_sha256': ledger,
        'relay_confirmed': products,
    }


def main():
    read_config = (BUILD / 'code/mtr_read_config.json').read_bytes()
    metadata = (json.dumps(make_metadata(read_config), indent=2, sort_keys=True) + '\n').encode()
    files = {name: (HERE / name).read_bytes() for name in DRIVERS}
    files['mtr_read_config.json'] = read_config
    files['trial_prepare_metadata.json'] = metadata
    manifest = {name: sha(content) for name, content in files.items()}
    relocations = {name: content.hex() for name, content in files.items()}
    payload = (
        'nvidia-smi -L\nset -eu\numask 077\n'
        'cd /tmp3/thsxw_cl722_mtr_trial_20261128\n'
        'timeout 90s /home/thsxw/cl464/venv310/bin/python -I -S -B - <<\'CL722_UPLOAD\'\n'
        'import hashlib, json\nfrom pathlib import Path\n'
        f'payload = json.loads({json.dumps(relocations, sort_keys=True)!r})\n'
        f'expected = json.loads({json.dumps(manifest, sort_keys=True)!r})\n'
        'root = Path("/tmp3/thsxw_cl722_mtr_trial_20261128")\n'
        'if root.resolve(strict=True) != root or Path.cwd() != root:\n'
        '    raise ValueError("upload root is not canonical")\n'
        'for name, content in payload.items():\n'
        '    path = root / name\n'
        '    if path.parent != root or path.exists() or path.is_symlink() or hashlib.sha256(bytes.fromhex(content)).hexdigest() != expected[name]:\n'
        '        raise ValueError(f"nonexclusive task path or digest mismatch: {name}")\n'
        'for name, content in payload.items():\n'
        '    path = root / name\n'
        '    with path.open("xb") as output:\n'
        '        output.write(bytes.fromhex(content))\n'
        '    observed = hashlib.sha256(path.read_bytes()).hexdigest()\n'
        '    if observed != expected[name]:\n'
        '        raise ValueError(f"post-write digest mismatch: {name}")\n'
        '    print("UPLOADED", name, observed)\n'
        'CL722_UPLOAD\n'
        'CUDA_VISIBLE_DEVICES=\'\' timeout 90s /home/thsxw/cl464/venv310/bin/python -B finalize_trial_bindings.py '
        f'{sha(metadata)}\n'
    ).encode()
    target = HERE / 'upload_142_trial_bindings_20261128.sh'
    with target.open('xb') as stream:
        stream.write(payload)
    print(f'{target.name} {sha(payload)}')
    print(json.dumps(manifest, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
