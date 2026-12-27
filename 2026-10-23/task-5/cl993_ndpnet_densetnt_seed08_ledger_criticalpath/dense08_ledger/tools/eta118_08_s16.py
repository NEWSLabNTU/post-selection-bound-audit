"""Estimate (not a measurement) of the 118 seed-08 training end, from probe118_route_01.txt:
last.pt mtime (end of the last finished epoch) + (30 - epoch) x that epoch's seconds. Usage: <python> -B eta118_08_s16.py <out (new)>"""
import datetime, json, re, sys
from pathlib import Path
t = (Path(__file__).resolve().parents[2] / 'n0_entry/records/probe118_route_01.txt').read_text(encoding='utf-8')
m0 = re.search(r'^LAST_EPOCH \{"seed": 20261008, "epoch": (\d+), "seconds": ([0-9.]+),', t, re.M)  # the probe cut this line at 171 characters
ep = {'epoch': int(m0.group(1)), 'seconds': float(m0.group(2))}
m = re.search(r' 5907239 (\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)\.\d+ \+0800 \S*last\.pt', t)
end15 = datetime.datetime.fromisoformat(m.group(1))
left = 30 - ep['epoch']
eta = end15 + datetime.timedelta(seconds=left * ep['seconds'])
out = (f"epoch {ep['epoch']} seconds {ep['seconds']:.1f}; last.pt written {end15.isoformat()} (+08:00)\n"
       f"remaining epochs {left} x {ep['seconds']:.1f} s = {left * ep['seconds'] / 3600:.2f} h\n"
       f"ESTIMATE training end {eta.strftime('%Y-%m-%d %H:%M')} +08:00 (assumes later epochs as long as epoch {ep['epoch']})\n")
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(out)
print(out, end='')
