"""CL1014-05 phase B: the end access line, written after the readback (or after a builder refusal), unless the builder
already wrote one (scan stop).  Counts come from the build receipt and the P3 readback console; nothing is assumed.
usage: python -I -B end_line.py FOLDER BUILDER_RC READBACK_CONSOLE_OR_NONE"""
import datetime, json, os, sys
from pathlib import Path
folder, builder_rc, rb = Path(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
log = folder / 'INPUT_PROCESS_ACCESS.jsonl'
lines = [json.loads(l) for l in log.read_text(encoding='utf-8').splitlines() if l.strip()] if log.exists() else []
if not lines:
    print('END_LINE_SKIPPED no start line (no scene was opened)'); sys.exit(0)
if lines[-1]['kind'] == 'end':
    print('END_LINE_SKIPPED the builder wrote the end line'); sys.exit(0)
start = lines[-1]
row = dict(access_accounting='build, not a read', kind='end', pid=os.getpid(), builder_pid=start['pid'],
           purpose=start['purpose'], file_set=start['file_set'], registered_windows=start['registered_windows'],
           window_manifest_sha256=start['window_manifest_sha256'], builder_rc=builder_rc,
           time=datetime.datetime.now().astimezone().isoformat())
receipt = folder / 'out' / 'build_receipt.json'
p3 = Path(rb).read_text(encoding='utf-8') if rb != 'NONE' and Path(rb).exists() else ''
if builder_rc == 0 and receipt.exists():
    r = json.loads(receipt.read_text(encoding='utf-8'))
    outside = [l for l in p3.splitlines() if l.startswith('P3 records=')]
    row.update(deserialized_scenarios=r['deserialized_scenes'], scan_deserialized_scenarios=r['scan_deserialized_scenes'],
               stored_scenarios=r['records'], output_future_field_count=r['future_fields_stored'],
               readback='P3_PASS' if 'P3_PASS' in p3.splitlines() else 'P3 not passed',
               readback_line=outside[0] if outside else '', outcome='built and read back')
else:
    row.update(deserialized_scenarios='unknown: the builder refused before its receipt', stored_scenarios='unknown',
               output_future_field_count=0, outcome='builder exit %d; see builder_console.txt' % builder_rc)
with log.open('a', encoding='utf-8') as h:
    h.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\n')
print('ACCESS_LINE ' + json.dumps(row, sort_keys=True, ensure_ascii=False))
