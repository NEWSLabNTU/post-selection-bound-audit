"""06 ledger duration and mean rate from a read133 record: launch time (launch.json) to finished_at.txt,
rows from the record's snapshot. Usage: python -B duration06.py <record path>"""
import datetime
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402
r = rd.load(sys.argv[1])
led = r['ledgers']['20261006']
t0 = datetime.datetime.fromisoformat(led['launch']['time'])
t1 = datetime.datetime.fromisoformat(led['finished_at.txt'])
rows = led['snapshot']['rows']
s = (t1 - t0).total_seconds()
print(f'launch {t0.isoformat(timespec="seconds")} finished {t1.isoformat(timespec="seconds")} exit {led["exit_code.txt"]}')
print(f'{s:.0f} s = {s / 3600:.2f} h; {rows:,} rows, {led["snapshot"]["windows"]} windows; mean {rows / s:.2f} rows/s')
print(f'sqlite {led["sqlite_bytes"]:,} B = {led["sqlite_bytes"] / rows:.1f} B/row; available now {r["available_bytes"] / 1e9:.2f} GB')
