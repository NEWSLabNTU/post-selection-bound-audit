"""CL543 stop report: the whole text and the result of the calls the scan listed as redirect_truncate without noclobber.
The two times come from records/s16_scan.main.detail.tsv.  Scope: that record and this session's transcript.
usage: python s16_scan_one_call_v1.py TRANSCRIPT_JSONL"""
import json
import pathlib
import sys

H = pathlib.Path(__file__).resolve().parent.parent
rows = [l.split('\t') for l in (H / 'records/s16_scan.main.detail.tsv').read_text(encoding='utf-8').splitlines()]
times = {r[0] for r in rows if r[1] == 'redirect_truncate' and r[2] != 'noclobber'}
shown = 0
with open(sys.argv[1], encoding='utf-8') as f:
    for raw in f:
        rec = json.loads(raw)
        if rec.get('timestamp') not in times:
            continue
        for x in (rec.get('message') or {}).get('content') or []:
            if isinstance(x, dict) and x.get('type') == 'tool_use':
                print('CALL %s\n%s\nEND_CALL' % (rec['timestamp'], x['input'].get('command', '')))
                shown += 1
print('CALLS %d' % shown)
