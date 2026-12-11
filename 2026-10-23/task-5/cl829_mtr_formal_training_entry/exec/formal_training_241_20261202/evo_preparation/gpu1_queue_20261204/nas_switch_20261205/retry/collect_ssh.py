"""Materialize exact returned bytes from the saved SSH record, not console truncation."""
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
number = int(sys.argv[1])
log = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{number:04d}_10.4.42.241'
meta = json.loads((log / 'meta.json').read_bytes())
assert meta['rc'] == 0, meta
raw = (log / 'stdout.txt').read_bytes()
observed = HERE / 'observed' / str(number)
observed.mkdir(parents=True, exist_ok=False)
manifest = []
for line in raw.decode('utf8').splitlines():
    for marker in ('CL829_RETRY_FILES ', 'CL829_RETRY_RUNTIME_FILES '):
        if line.startswith(marker):
            for item in json.loads(line[len(marker):]):
                data = base64.b64decode(item.pop('base64'), validate=True)
                assert len(data) == item['bytes'] and hashlib.sha256(data).hexdigest() == item['sha256']
                assert Path(item['name']).name == item['name']
                (observed / item['name']).write_bytes(data)
                manifest.append(item)
    if line.startswith('CL829_RETRY_CURRENT '):
        state = json.loads(line[len('CL829_RETRY_CURRENT '):])
        state['ssh_record'] = str(log)
        state['ssh_stdout_sha256'] = hashlib.sha256(raw).hexdigest()
        state['resource_readback'] = raw.decode('utf8').split('CL829_RETRY_CURRENT ', 1)[0]
        path = HERE / f'CURRENT_RETRY_READBACK_{number}.json'
        path.write_bytes((json.dumps(state, indent=2, sort_keys=True) + '\n').encode())
        summary = {'observed_utc': state['observed_utc'], 'parent_completed_epochs': state['parent_end']['completed_epochs'],
                   'epoch3_training_minutes': state['epoch3_timing']['training_span_seconds'] / 60,
                   'parent_checkpoint': state['parent_checkpoint'],
                   'seeds': [{k: row.get(k) for k in ('seed','attempt_id','launch','exit','last_step','last_event','binding_config_sha256','entry_code_sha256','restored_and_archive_events')} for row in state['seeds']]}
        print(json.dumps(summary, indent=2, sort_keys=True))
        print('readback_path', path)
(observed / 'RETURNED_FILES.json').write_bytes((json.dumps({'ssh_record':str(log),'files':manifest},indent=2,sort_keys=True)+'\n').encode())
print('returned_files', len(manifest))
