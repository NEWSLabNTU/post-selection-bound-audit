"""CL1017-12 section 2: first-hour rate of the DenseTNT 08 ledger on 133 beside MTR, written to 133 as RATE_1H.json.

Usage: <python> -B rate1h08.py <first-progress record> <tag> [--now] [--target DIR]
  <first-progress record>: n0_entry/records/<name> of scripts_r2/read08_root.sh taken right after the launch; the
      boundary of ledger 20261008 in it (first window commit seen after the reading started) is point 1.
  Waits on the PC until point 1 + 3600 s (not with --now), then on 133, read-only:
      read08_root.sh solo 600   -> its 20261008 boundary is point 2 (record n0_entry/records/rate1h08_read_<tag>.txt);
      poll133_08_r2.sh          -> processes on the card with owner and name (record rate1h08_poll_<tag>.txt).
  rows_per_s      = (rows2 - rows1) / (seen2 - seen1), boundary to boundary.
  solo_rows_per_s = the 07 main ledger on 133 with no other ledger of ours (teacup1117 present), boundary to boundary
                    over its first 67 min: dense07_concurrency/records/server_10_both.txt -> server_13_both.txt,
                    windows 4 -> 394; recomputed here and checked against rate133_07_bases_01.txt (58.96 rows/s).
  ratio           = rows_per_s / solo_rows_per_s;  time = seen2;  gpu_processes = the poll's processes.
  Then write_rate1h08.sh writes these five fields as RATE_1H.json into --target (default the 08 root dir; no overwrite),
  record rate1h08_write_<tag>.txt; local copies: outputs/RATE_1H_<tag>.json and outputs/RATE1H08_<tag>.txt (detail).
Exit 0 written; 2 a point is missing (nothing written). No signal, no other write on 133.
"""
import base64
import datetime
import json
import re
import subprocess
import sys
import time
from pathlib import Path

D = Path(__file__).resolve().parents[1]
CP = D.parent
REC = CP / 'n0_entry/records'
N133 = CP / 'n0_entry/tools/n0_133.py'
ROOT = '/var/tmp/thsxw_dense08_root_20261211'
R07 = CP / 'dense07_concurrency/records'


def remote_json(text):
    body = text.split('--- remote output ---\n', 1)[1].split('--- end ---', 1)[0] if '--- remote output ---' in text else text
    return json.loads([x for x in body.splitlines() if x.startswith('{')][-1])


def boundary(j, seed):
    b = j['ledgers'][str(seed)].get('boundary')
    if not b or b.get('rows') is None:
        raise LookupError(f'no boundary for {seed}')
    return datetime.datetime.fromisoformat(b['seen']), int(b['rows']), int(b['windows'])


def rate(p1, p2):
    s = (p2[0] - p1[0]).total_seconds()
    return (p2[1] - p1[1]) / s, s


def solo_basis():
    a = boundary(remote_json((R07 / 'server_10_both.txt').read_text(encoding='utf-8', errors='replace')), 20261007)
    b = boundary(remote_json((R07 / 'server_13_both.txt').read_text(encoding='utf-8', errors='replace')), 20261007)
    r, s = rate(a, b)
    stored = (R07 / 'rate133_07_bases_01.txt').read_text(encoding='utf-8')
    line = f'first boundary {a[0]:%H:%M:%S} -> latest boundary {b[0]:%H:%M:%S}: {b[1] - a[1]:,} rows / {s:.0f} s = {r:.2f} rows/s'
    assert line in stored, ('07 basis does not match the stored record', line)
    return r, dict(first=a[0].isoformat(), last=b[0].isoformat(), rows=b[1] - a[1], seconds=s, windows=[a[2], b[2]],
                   records=['server_10_both.txt', 'server_13_both.txt'], stored_line=line)


def gpu_processes(poll_text, writer_pid=None):
    out = []
    for m in re.finditer(r'^APP pid=(\d+) uid=(\S+) user=(\S+) mem=(\d+)\s*MiB gpu=(\S+) name=\s*(.*)$', poll_text, re.M):
        out.append(dict(pid=int(m.group(1)), user=m.group(3), uid=m.group(2), used_mib=int(m.group(4)),
                        name=m.group(6).strip(), dense08_writer=writer_pid is not None and int(m.group(1)) == writer_pid))
    n_app = len(re.findall(r'^APP ', poll_text, re.M))
    assert n_app == len(out) and 'APPS_BEGIN' in poll_text and 'APPS_END' in poll_text, ('poll not parsed', n_app, len(out))
    return out


def build(p1, p2, solo, procs):
    r, _ = rate(p1, p2)
    return dict(rows_per_s=round(r, 3), solo_rows_per_s=round(solo, 3), ratio=round(r / solo, 4),
                time=p2[0].isoformat(), gpu_processes=procs)


def run133(record, script, *args):
    subprocess.run([sys.executable, '-B', str(N133), 'run', record, str(D / script), *args], capture_output=True, timeout=1200)
    text = (REC / record).read_text(encoding='utf-8', errors='replace')
    assert text.rstrip().endswith('EXIT 0'), ('remote call failed', record)
    return text


def main():
    first, tag = sys.argv[1], sys.argv[2]
    target = sys.argv[sys.argv.index('--target') + 1] if '--target' in sys.argv else ROOT
    solo, basis = solo_basis()
    p1 = boundary(remote_json(Path(first).read_text(encoding='utf-8', errors='replace')), 20261008)
    wake = p1[0] + datetime.timedelta(seconds=3600)
    print('point 1', p1[0].isoformat(), 'rows', p1[1], 'wake at', wake.isoformat(), flush=True)
    while '--now' not in sys.argv and datetime.datetime.now().astimezone() < wake:
        time.sleep(min(60.0, max(1.0, (wake - datetime.datetime.now().astimezone()).total_seconds())))
    j2 = remote_json(run133(f'rate1h08_read_{tag}.txt', 'scripts_r2/read08_root.sh', 'solo', '600'))
    poll = run133(f'rate1h08_poll_{tag}.txt', 'scripts_r2/poll133_08_r2.sh')
    try:
        p2 = boundary(j2, 20261008)
    except LookupError as e:
        print('EXIT 2', e, flush=True); sys.exit(2)
    writer = j2['ledgers']['20261008'].get('writer_pid')
    procs = gpu_processes(poll, writer)
    doc = build(p1, p2, solo, procs)
    data = json.dumps(doc, indent=2).encode('utf-8')
    wtext = run133(f'rate1h08_write_{tag}.txt', 'scripts_r2/write_rate1h08.sh', target, base64.b64encode(data).decode('ascii'))
    with open(D / f'outputs/RATE_1H_{tag}.json', 'xb') as f:
        f.write(data)
    mtr = [p for p in procs if p['user'] == 'thsxw' and not p['dense08_writer']]
    detail = [f'point 1 {p1[0].isoformat()} rows {p1[1]} windows {p1[2]} ({first})',
              f'point 2 {p2[0].isoformat()} rows {p2[1]} windows {p2[2]} (rate1h08_read_{tag}.txt)',
              f'rows_per_s {doc["rows_per_s"]} = {p2[1] - p1[1]} rows / {(p2[0] - p1[0]).total_seconds():.1f} s',
              f'solo_rows_per_s {doc["solo_rows_per_s"]} basis {json.dumps(basis)}',
              f'ratio {doc["ratio"]} (12-07 rule: continue together at >= 0.6)',
              f'own-account processes on the card other than the 08 writer {writer}: {json.dumps(mtr)}',
              'write: ' + ' | '.join(x for x in wtext.splitlines() if x.startswith('WROTE'))]
    with open(D / f'outputs/RATE1H08_{tag}.txt', 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(detail) + '\n')
    print('\n'.join(detail), flush=True)


if __name__ == '__main__':
    main()
