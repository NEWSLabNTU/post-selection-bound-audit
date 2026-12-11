"""Report the superset counts and freeze the registered storage choice."""
import datetime
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

ROOT = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
GB = 1_000_000_000


def load(name):
    return json.loads((ROOT/name).read_text())


def save(name, data):
    with (ROOT/name).open('x') as stream:
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write('\n')


def main():
    data = load('A4_INPUT_SUMMARY.json')
    data.update(load('ANNOTATION_COVERAGE.json'))
    n_actions = sum(data['actions'].values())
    n_windows = data['windows_after']
    assert n_windows == data['actions']['native']
    data['actions_per_seed'] = n_actions
    data['estimated_forward_seconds_per_seed'] = n_actions / 1_688_922 * 1515.6
    # CL131 bound per-action overhead plus ZIP, side data and full native S0 per window.
    ledger = {
        'full': n_actions * (6*60*5*4 + 163) + n_windows * (6*60*5*4 + 16_384),
        'xy30': n_actions * (6*30*2*4 + 163) + n_windows * (6*60*5*4 + 16_384),
    }
    data['formal_bytes'] = int(subprocess.check_output(['du', '-sB1', ROOT], text=True).split()[0])
    free = shutil.disk_usage('/mnt/evo').free
    data['available_bytes'] = free
    data['estimated_ledger_bytes_per_seed'] = ledger
    reserve = {store: free - 3 * size - 10*GB for store, size in ledger.items()}
    data['R_bytes'] = reserve
    store = next((store for store in ('full', 'xy30') if reserve[store] >= 70*GB), None)
    data['store'] = store
    save('INPUT_SUMMARY.json', data)
    now = datetime.datetime.now().astimezone().isoformat()
    with (ROOT/'RUN_STATE.md').open('a') as stream:
        stream.write(f'\n{now} A6–A7 superset counts and storage estimate\n\n```json\n')
        json.dump(data, stream, indent=2, sort_keys=True)
        stream.write('\n```\n')
    if store is None:
        save('STOP_storage', dict(reason='both R values below 70 GB', R_bytes=reserve))
        raise SystemExit('both R values below 70 GB')
    save('STORAGE_POLICY.json', dict(store=store, R_bytes=reserve, ledger_bytes_per_seed=ledger,
                                     current_free_bytes=free, reserved_seeds=3, margin_bytes=10*GB))
    names = ('INPUT_SUMMARY.json', 'STORAGE_POLICY.json', 'CONFIG_DIFF_CL250.json')
    files = {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
    files['cache/WINDOWS.jsonl'] = data['cache_index_sha256']
    save('DONE_inputs_shared', dict(time=now, artifacts=files))


if __name__ == '__main__':
    main()
