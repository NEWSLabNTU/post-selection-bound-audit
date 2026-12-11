"""STAND-IN for the bound entry, for the local WSL rehearsal only. Never deployed to a server.

Mimics what the trial scripts observe of the real entry (predict_ledger_133.py): the same arguments; refuses an
existing output directory; the same two tables and metadata keys; one commit per window in windows.jsonl order
through Python's default sqlite3 connection (5 s busy timeout); finite 6 x 60 x 2 paths and six scores with
top_index = argmax; receipt.json and LEDGER_RESULT at the end. Rates and stop points come from environment
variables: STANDIN_ROWS_PER_S, STANDIN_MAX_ROWS, STANDIN_EXIT, STANDIN_ADAPTER_SHA, and a per-seed
finish flag file STANDIN_FINISH_DIR/finish_<seed> checked before each window. It also records the longest
time a commit had to wait (to show the readers never hold the lock for long).
"""
import argparse
import hashlib
import json
import math
import os
import sqlite3
import struct
import sys
import time
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from shared_actions import actions  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


ap = argparse.ArgumentParser()
for name in ('--model', '--checkpoint', '--inputs', '--output', '--device'):
    ap.add_argument(name, required=name != '--device')
ap.add_argument('--seed', type=int, required=True)
args = ap.parse_args()
rate = float(os.environ.get('STANDIN_ROWS_PER_S', '300'))
max_rows = int(os.environ.get('STANDIN_MAX_ROWS', '50000'))
exit_code = int(os.environ.get('STANDIN_EXIT', '0'))
out = Path(args.output)
out.mkdir(parents=True, exist_ok=False)
ck = Path(args.checkpoint)
ckh = sha(ck)
db = sqlite3.connect(out / 'predictions.sqlite')
db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
db.execute('CREATE TABLE predictions (model TEXT,seed INTEGER,checkpoint_sha256 TEXT,window_id TEXT,sdc_id INTEGER,anchor INTEGER,action TEXT,consumed_ids TEXT,outgoing INTEGER,incoming INTEGER,top_index INTEGER,xy60 BLOB,scores BLOB,PRIMARY KEY(window_id,action)) WITHOUT ROWID')
inputs = Path(args.inputs)
metadata = dict(model=args.model, seed=args.seed, checkpoint=str(ck), checkpoint_sha256=ckh, rehearsal=False,
                frame='WOMD world xy metres', xy_dtype='<f8', xy_shape=[6, 60, 2], scores_dtype='<f8',
                mode_order='native unchanged; zero-based; top_index=argmax(scores)', comparison='xy60[:, :30, :]',
                action_table_sha256=sha(inputs / 'windows.jsonl'),
                adapter_sha256=os.environ.get('STANDIN_ADAPTER_SHA', sha(__file__)),
                action_code_sha256=sha(HERE / 'shared_actions.py'))
db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in metadata.items()])
db.commit()
count = 0
worst_commit = 0.0
finish_flag = Path(os.environ.get('STANDIN_FINISH_DIR', '/nonexistent')) / ('finish_%d' % args.seed)
for row in (json.loads(x) for x in (inputs / 'windows.jsonl').read_text().splitlines()):
    if count >= max_rows or finish_flag.exists():
        break
    for n, (key, roster, outgoing, incoming) in enumerate(actions(row, False)):
        base = (args.seed % 97) + n + len(roster)
        xy = [math.sin(base + i * 0.01) * 50 for i in range(720)]
        scores = [math.cos(base + i) for i in range(6)]
        top = max(range(6), key=lambda i: scores[i])
        db.execute('INSERT INTO predictions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)',
                   (args.model, args.seed, ckh, row['window_id'], row['sdc_id'], 20, key, json.dumps(roster),
                    outgoing, incoming, top, struct.pack('<720d', *xy), struct.pack('<6d', *scores)))
        count += 1
        time.sleep(1 / rate)
    t = time.monotonic()
    db.commit()
    worst_commit = max(worst_commit, time.monotonic() - t)
db.close()
summary = dict(**metadata, predictions=count, sqlite_bytes=(out / 'predictions.sqlite').stat().st_size,
               prediction_sha256=sha(out / 'predictions.sqlite'), standin_worst_commit_seconds=worst_commit)
if exit_code == 0:
    (out / 'receipt.json').write_text(json.dumps(summary, indent=2))
print('LEDGER_RESULT', json.dumps(summary), flush=True)
sys.exit(exit_code)
