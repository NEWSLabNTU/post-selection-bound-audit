"""NDPNet seed 20261007 (118 GPU0) update rate per segment, from saved progress118_ndp records only.

Usage: python -B rate118_07_segments.py <record> [<record> ...]   (records under dense07_concurrency/records)
Points per record: (gpu_memory.jsonl mtime, optimizer_updates of its last epoch_end row) and (log mtime, updates of
the last ADAMW_UPDATED line). Both mtimes are the times of those last lines when nothing was written after them.
Prints each point and the rate between consecutive distinct points, marking segments that overlap NDPNet 08
(started 2026-12-07 21:27:41 on GPU1, waiter STARTED event in seed08_prep/records/deploy_ndp08_01.txt).
"""
import datetime
import json
import sys
from pathlib import Path

REC = Path(__file__).resolve().parent.parent / 'records'
S08 = datetime.datetime.fromisoformat('2026-12-07T21:27:41+08:00')
pts = {}
for name in sys.argv[1:]:
    text = (REC / name).read_text(encoding='utf-8')
    line = next(x for x in text.splitlines() if 'PROGRESS ' in x)
    p = json.loads(line[line.index('PROGRESS ') + len('PROGRESS '):])['20261007']
    ends = [r for r in p['gpu_memory'] if r['event'] == 'epoch_end']
    pts[datetime.datetime.fromisoformat(p['gpu_memory_mtime'])] = (ends[-1]['optimizer_updates'], f'{name} epoch_end')
    u = json.loads(p['log']['last_update'][0])['updates']
    pts[datetime.datetime.fromisoformat(p['log']['mtime'])] = (u, f'{name} last ADAMW')
items = sorted(pts.items())
for t, (u, src) in items:
    print(f'{t.isoformat(timespec="seconds")} update {u:,} ({src})')
for (t0, (u0, _)), (t1, (u1, _)) in zip(items, items[1:]):
    h = (t1 - t0).total_seconds() / 3600
    ov = 'all with 08' if t0 >= S08 else ('none with 08' if t1 <= S08 else
                                         f'{(t1 - S08).total_seconds() / 60:.0f} of {h * 60:.0f} min with 08')
    print(f'{t0:%m-%d %H:%M:%S} -> {t1:%m-%d %H:%M:%S}: {(u1 - u0) / h:,.0f} updates/h over {h:.2f} h ({ov})')
