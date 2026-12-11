#!/usr/bin/env python3
import datetime as dt
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path('/mnt/disk1/thsxw/unitraj_av2_v1')
DATA = ROOT / 'data/raw/nuplan'
ZIPS = DATA / 'zips'
MAN = DATA / 'manifest'
REPORT = ROOT / 'reports/NUPLAN_DOWNLOAD_2026-10-16.md'
SUMMARY = MAN / 'SUMMARY.json'
EVENTS = MAN / 'events.tsv'
PIDS = MAN / 'PIDS.tsv'
SHA_FILE = MAN / 'SHA256SUMS.txt'
TEST_REPORT = MAN / 'concurrency_test.json'
EXPECTED_SUMMARY_SHA = '2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5'
ORDER = ['train_boston', 'train_pittsburgh', 'train_singapore', 'test',
         'train_vegas_1', 'train_vegas_2', 'train_vegas_3',
         'train_vegas_4', 'train_vegas_5', 'train_vegas_6', 'val']
ADOPTED_BOSTON_PID = 3810978
TB = 1_000_000_000_000
active = {}
owned_pids = set()
stop_reason = None


def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')


def append(path, text):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(text)
        f.flush()
        os.fsync(f.fileno())


def event(kind, detail):
    append(EVENTS, f'{now()}\t{kind}\t{detail}\n')


def report(text=''):
    append(REPORT, text + '\n')


def sha256_file(path):
    p = subprocess.run(['nice', '-n', '19', 'ionice', '-c3', 'sha256sum', str(path)],
                       text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError(f'sha256sum failed for {path}: {p.stderr.strip()}')
    return p.stdout.split()[0]


def process_alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


def proc_owner(pid):
    p = subprocess.run(['ps', '-o', 'user=', '-p', str(pid)], text=True, capture_output=True)
    return p.stdout.strip()


def safe_terminate(pid, reason):
    if pid not in owned_pids:
        raise RuntimeError(f'refusing to terminate unrecorded PID {pid}')
    if not process_alive(pid):
        return
    if proc_owner(pid) != 'thsxw':
        raise RuntimeError(f'refusing to terminate PID {pid}: owner mismatch')
    os.kill(pid, signal.SIGTERM)
    event('OWN_CURL_TERMINATED', f'pid={pid} reason={reason}')


def stop_all(reason):
    global stop_reason
    stop_reason = reason
    event('CONCURRENT_MANAGER_STOP', reason)
    report('')
    report('## Concurrent manager stop')
    report('')
    report(f'- Time: {now()}')
    report(f'- Reason: {reason}')
    report('- All terminations, if needed, were limited to this manager’s recorded PIDs; `.part` files were retained.')
    for item in list(active.values()):
        if item['pid'] in owned_pids:
            try:
                safe_terminate(item['pid'], 'global stop condition')
            except Exception as e:
                event('TERMINATE_ERROR', str(e))
    raise SystemExit(1)


def read_expected():
    if sha256_file(SUMMARY) != EXPECTED_SUMMARY_SHA:
        stop_all('SUMMARY.json SHA256 mismatch')
    raw = json.loads(SUMMARY.read_text(encoding='utf-8'))['stats']
    out = {}
    for name in ORDER:
        x = raw[name]
        out[name] = {
            'name': name,
            'size': round(float(x['archive_GB']) * 1_000_000_000),
            'etag': x['ETag'],
            'url': x['source_url'],
            'shards': int(x['DB_shards']),
            'recordings': int(x['recordings']),
        }
    return out


EXPECTED = read_expected()


def paths(name):
    filename = EXPECTED[name]['url'].rsplit('/', 1)[-1]
    final = ZIPS / filename
    return final, Path(str(final) + '.part')


def disk_available():
    return shutil.disk_usage('/mnt/disk1').free


def head_check(name):
    x = EXPECTED[name]
    final, part = paths(name)
    if final.exists():
        stop_all(f'{name}: refusing to overwrite existing final file')
    required = x['size'] + TB
    free = disk_available()
    if free < required:
        stop_all(f'{name}: insufficient space {free} < {required}')
    headers = MAN / f'{name}.concurrent.head.txt'
    with open(headers, 'wb') as h:
        p = subprocess.run(['curl', '--head', '--location', '--silent', '--show-error',
                            '--dump-header', '-', '--output', '/dev/null', '--max-time', '180', x['url']],
                           stdout=h, stderr=subprocess.PIPE)
    text = headers.read_text(encoding='latin-1')
    codes = re.findall(r'^HTTP/\S+\s+(\d+)', text, re.M)
    status = int(codes[-1]) if codes else None
    if status in (401, 403):
        stop_all(f'{name}: HEAD returned HTTP {status}; authentication forbidden')
    if p.returncode or status != 200:
        stop_all(f'{name}: HEAD failed rc={p.returncode} status={status}')
    lengths = re.findall(r'^content-length:\s*(\d+)\s*$', text, re.I | re.M)
    etags = re.findall(r'^etag:\s*(.*?)\s*$', text, re.I | re.M)
    length = int(lengths[-1]) if lengths else None
    etag = etags[-1].strip().rstrip('\r') if etags else None
    if length != x['size']:
        stop_all(f'{name}: HEAD Content-Length mismatch {length} != {x["size"]}')
    if etag != x['etag']:
        stop_all(f'{name}: HEAD ETag mismatch {etag!r} != {x["etag"]!r}')
    event('HEAD_OK', f'{name} status=200 bytes={length} etag={etag} free={free}')
    return part


def launch(name):
    part = head_check(name)
    x = EXPECTED[name]
    stats = MAN / f'{name}.concurrent.curl_stats.txt'
    err = MAN / f'{name}.concurrent.curl_stderr.txt'
    stats_f = open(stats, 'wb')
    err_f = open(err, 'wb')
    cmd = ['nice', '-n', '19', 'ionice', '-c3', 'curl', '--fail', '--location',
           '--continue-at', '-', '--output', str(part), '--silent', '--show-error',
           '--write-out', 'http_code=%{http_code}\nsize_download=%{size_download}\ntime_total=%{time_total}\nspeed_download=%{speed_download}\n',
           x['url']]
    p = subprocess.Popen(cmd, stdout=stats_f, stderr=err_f, start_new_session=True)
    stats_f.close(); err_f.close()
    owned_pids.add(p.pid)
    active[name] = {'pid': p.pid, 'popen': p, 'part': part, 'start': now(), 'adopted': False}
    append(PIDS, f'{name}\t{p.pid}\t{active[name]["start"]}\t\t\n')
    event('DOWNLOAD_START_CONCURRENT', f'{name} pid={p.pid} prior_bytes={part.stat().st_size if part.exists() else 0}')
    return p.pid


def adopt_boston():
    name = 'train_boston'
    final, part = paths(name)
    if not process_alive(ADOPTED_BOSTON_PID) or proc_owner(ADOPTED_BOSTON_PID) != 'thsxw':
        stop_all('recorded Boston PID is not alive or owner mismatched')
    active[name] = {'pid': ADOPTED_BOSTON_PID, 'popen': None, 'part': part,
                    'start': '2026-10-16T21:24:52+08:00', 'adopted': True}
    event('BOSTON_ADOPTED', f'pid={ADOPTED_BOSTON_PID} bytes={part.stat().st_size}')


def counters():
    fields = list(map(int, Path('/proc/stat').read_text().splitlines()[0].split()[1:]))
    total = sum(fields); iowait = fields[4]
    rx = tx = 0
    for line in Path('/proc/net/dev').read_text().splitlines()[2:]:
        iface, vals = line.split(':', 1)
        if iface.strip() == 'lo':
            continue
        nums = list(map(int, vals.split()))
        rx += nums[0]; tx += nums[8]
    return {'total': total, 'iowait': iowait, 'rx': rx, 'tx': tx, 'time': time.time()}


def interval_metrics(start, end):
    elapsed = end['time'] - start['time']
    dticks = end['total'] - start['total']
    return {
        'seconds': elapsed,
        'iowait_percent': 100.0 * (end['iowait'] - start['iowait']) / dticks if dticks else 0.0,
        'network_rx_Bps': (end['rx'] - start['rx']) / elapsed,
        'network_tx_Bps': (end['tx'] - start['tx']) / elapsed,
    }


def snapshot_sizes(names):
    return {n: (paths(n)[1].stat().st_size if paths(n)[1].exists() else 0) for n in names}


def run_interval(label, names, seconds=900):
    vm = MAN / f'{label}.vmstat.txt'
    io = MAN / f'{label}.iostat.txt'
    with open(vm, 'wb') as vf, open(io, 'wb') as inf:
        subprocess.run(['vmstat', '1', '2'], stdout=vf, stderr=subprocess.STDOUT)
        subprocess.run(['iostat', '-x', '1', '2'], stdout=inf, stderr=subprocess.STDOUT)
    sizes0 = snapshot_sizes(names); c0 = counters(); t0 = now()
    event('TEST_INTERVAL_START', f'{label} names={",".join(names)} sizes={sizes0}')
    time.sleep(seconds)
    sizes1 = snapshot_sizes(names); c1 = counters(); t1 = now()
    speeds = {n: (sizes1[n] - sizes0[n]) / seconds for n in names}
    metrics = interval_metrics(c0, c1)
    result = {'label': label, 'start': t0, 'end': t1, 'sizes_start': sizes0,
              'sizes_end': sizes1, 'speeds_Bps': speeds,
              'total_speed_Bps': sum(speeds.values()), **metrics}
    event('TEST_INTERVAL_END', f'{label} total_Bps={result["total_speed_Bps"]:.2f} iowait={metrics["iowait_percent"]:.3f} rx_Bps={metrics["network_rx_Bps"]:.2f}')
    return result


def validate(name):
    x = EXPECTED[name]
    final, part = paths(name)
    if not part.exists():
        stop_all(f'{name}: .part missing after curl exit')
    size = part.stat().st_size
    if size != x['size']:
        stop_all(f'{name}: size mismatch after curl exit {size} != {x["size"]}')
    sha = sha256_file(part)
    listing = MAN / f'{name}.unzip-l.txt'
    with open(listing, 'wb') as f:
        p = subprocess.run(['nice', '-n', '19', 'ionice', '-c3', 'unzip', '-l', str(part)],
                           stdout=f, stderr=subprocess.STDOUT)
    if p.returncode:
        stop_all(f'{name}: unzip -l failed rc={p.returncode}')
    lines = listing.read_text(encoding='utf-8', errors='surrogateescape').splitlines()
    members = []
    for line in lines:
        m = re.match(r'^\s*\d+\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+(.*)$', line)
        if m: members.append(m.group(1))
    dbs = [Path(m).name for m in members if m.endswith('.db')]
    recordings = {re.sub(r'_\d+_\d+\.db$', '', x) for x in dbs}
    if len(dbs) != x['shards']:
        stop_all(f'{name}: DB count mismatch {len(dbs)} != {x["shards"]}')
    if len(recordings) != x['recordings']:
        stop_all(f'{name}: recording count mismatch {len(recordings)} != {x["recordings"]}')
    if final.exists():
        stop_all(f'{name}: final appeared before rename; refusing overwrite')
    os.rename(part, final)
    append(SHA_FILE, f'{sha}  {final}\n')
    report('')
    report(f'### {name} concurrent completion')
    report('')
    report(f'- URL: {x["url"]}')
    report(f'- Bytes: {size}')
    report(f'- ETag: `{x["etag"]}`')
    report(f'- SHA256: `{sha}`')
    report(f'- DB members: {len(dbs)} / expected {x["shards"]}')
    report(f'- Recordings: {len(recordings)} / expected {x["recordings"]}')
    report(f'- Completed: {now()}')
    event('VERIFIED_CONCURRENT', f'{name} sha256={sha} bytes={size}')


def check_finished():
    for name, item in list(active.items()):
        pid = item['pid']
        p = item['popen']
        if p is not None:
            rc = p.poll()
            if rc is None:
                continue
            if rc != 0:
                stop_all(f'{name}: curl exited {rc}; .part retained')
        else:
            if process_alive(pid):
                continue
        append(PIDS, f'{name}\t{pid}\t{item["start"]}\t{now()}\t0\n')
        del active[name]
        validate(name)


def wait_for_slots(limit):
    while len(active) >= limit:
        check_finished()
        time.sleep(10)


def main():
    report('')
    report('## Concurrency adjustment')
    report('')
    report(f'- New manager start: {now()}')
    report('- Boston curl was preserved and adopted; the old serial manager alone was stopped.')
    report('- All downloads, SHA256, and `unzip -l` checks run with `nice -n 19 ionice -c3`.')
    adopt_boston()

    baseline = run_interval('baseline_boston_only_60s', ['train_boston'], 60)
    launch('train_pittsburgh')
    phase2 = run_interval('test_2_downloads_15m', ['train_boston', 'train_pittsburgh'], 900)
    launch('train_singapore')
    launch('test')
    phase4 = run_interval('test_4_downloads_15m', ['train_boston', 'train_pittsburgh', 'train_singapore', 'test'], 900)

    gain = ((phase4['total_speed_Bps'] / phase2['total_speed_Bps']) - 1.0) * 100.0 if phase2['total_speed_Bps'] else 0.0
    iowait_rise = phase4['iowait_percent'] - baseline['iowait_percent']
    chosen = 4
    reasons = []
    if gain < 30.0:
        chosen = 2; reasons.append(f'4-vs-2 total speed gain {gain:.2f}% < 30%')
    if iowait_rise > 10.0:
        chosen = 2; reasons.append(f'iowait rose {iowait_rise:.2f} percentage points > 10')
    if chosen == 4:
        reasons.append(f'4-vs-2 gain {gain:.2f}% and iowait rise {iowait_rise:.2f} pp passed thresholds')

    result = {'baseline': baseline, 'two_downloads': phase2, 'four_downloads': phase4,
              'four_vs_two_gain_percent': gain, 'iowait_rise_pp': iowait_rise,
              'chosen_concurrency': chosen, 'decision_reasons': reasons}
    TEST_REPORT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    report('')
    report('### Concurrency test results')
    report('')
    report(f'- Baseline Boston-only: {baseline["total_speed_Bps"]:.2f} B/s; whole-host iowait {baseline["iowait_percent"]:.3f}%; network RX {baseline["network_rx_Bps"]:.2f} B/s.')
    report(f'- 2 downloads: Boston {phase2["speeds_Bps"]["train_boston"]:.2f} B/s; Pittsburgh {phase2["speeds_Bps"]["train_pittsburgh"]:.2f} B/s; total {phase2["total_speed_Bps"]:.2f} B/s; iowait {phase2["iowait_percent"]:.3f}%; network RX {phase2["network_rx_Bps"]:.2f} B/s.')
    report(f'- 4 downloads: Boston {phase4["speeds_Bps"]["train_boston"]:.2f} B/s; Pittsburgh {phase4["speeds_Bps"]["train_pittsburgh"]:.2f} B/s; Singapore {phase4["speeds_Bps"]["train_singapore"]:.2f} B/s; test {phase4["speeds_Bps"]["test"]:.2f} B/s; total {phase4["total_speed_Bps"]:.2f} B/s; iowait {phase4["iowait_percent"]:.3f}%; network RX {phase4["network_rx_Bps"]:.2f} B/s.')
    report(f'- 4-vs-2 total-speed gain: {gain:.2f}%. Iowait rise vs baseline: {iowait_rise:.2f} percentage points.')
    report(f'- Final concurrency: **{chosen}**. Decision: {"; ".join(reasons)}.')
    remaining = sum(max(0, EXPECTED[n]['size'] - (paths(n)[1].stat().st_size if paths(n)[1].exists() else (EXPECTED[n]['size'] if paths(n)[0].exists() else 0))) for n in ORDER)
    chosen_speed = phase4['total_speed_Bps'] if chosen == 4 else phase2['total_speed_Bps']
    eta_seconds = remaining / chosen_speed if chosen_speed > 0 else 0
    eta = dt.datetime.now().astimezone() + dt.timedelta(seconds=eta_seconds)
    report(f'- Revised raw-download ETA at measured selected speed: {eta.isoformat(timespec="minutes")} (about {eta_seconds/86400:.2f} days, excluding final checksum/listing overhead).')
    event('CONCURRENCY_DECISION', f'chosen={chosen} gain_percent={gain:.2f} iowait_rise_pp={iowait_rise:.2f} eta={eta.isoformat()}')

    if chosen == 2:
        for n in ('train_singapore', 'test'):
            if n in active:
                safe_terminate(active[n]['pid'], 'fallback to concurrency 2 after test')
                p = active[n]['popen']
                if p is not None:
                    p.wait(timeout=30)
                del active[n]

    queue = [n for n in ORDER if n not in active and not paths(n)[0].exists()]
    while queue or active:
        check_finished()
        while queue and len(active) < chosen:
            n = queue.pop(0)
            launch(n)
        time.sleep(10)

    report('')
    report('## Concurrent download completion')
    report('')
    report(f'- Completed: {now()}')
    report('- All 11 authorized DB archives completed size, SHA256, and `unzip -l`/recording-count checks.')
    event('ALL_COMPLETE_CONCURRENT', '11 DB archives verified')
    subprocess.run(['sha256sum', str(REPORT)], stdout=open(str(REPORT) + '.sha256', 'w'))


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        stop_all(f'unexpected concurrent manager error: {type(e).__name__}: {e}')
