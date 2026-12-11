#!/usr/bin/env python3
import concurrent.futures
import datetime as dt
import hashlib
import json
import math
import os
import re
import shutil
import signal
import subprocess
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
STATE_FILE = MAN / 'resilient_manager_state.json'
EXPECTED_SUMMARY_SHA = '2b1b0433567a9db85fcf8375bde563c86691a505a80827287a678d7fd9b3d9c5'
ORDER = ['train_boston', 'train_pittsburgh', 'train_singapore', 'test',
         'train_vegas_1', 'train_vegas_2', 'train_vegas_3',
         'train_vegas_4', 'train_vegas_5', 'train_vegas_6', 'val']
MAX_CONCURRENT = 4
MAX_RETRIES = 20
TB = 1_000_000_000_000
active = {}
states = {}
report_lock = __import__('threading').Lock()


def now():
    return dt.datetime.now().astimezone().isoformat(timespec='seconds')


def append(path, text):
    with open(path, 'a', encoding='utf-8') as f:
        f.write(text); f.flush(); os.fsync(f.fileno())


def event(kind, detail):
    append(EVENTS, f'{now()}\t{kind}\t{detail}\n')


def report(text=''):
    with report_lock:
        append(REPORT, text + '\n')


def run_low(cmd, **kwargs):
    return subprocess.run(['nice', '-n', '19', 'ionice', '-c3', *cmd], **kwargs)


def sha256_file(path):
    p = run_low(['sha256sum', str(path)], text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError(f'sha256sum failed: {p.stderr.strip()}')
    return p.stdout.split()[0]


def load_expected():
    if sha256_file(SUMMARY) != EXPECTED_SUMMARY_SHA:
        raise RuntimeError('SUMMARY.json SHA256 mismatch')
    raw = json.loads(SUMMARY.read_text(encoding='utf-8'))['stats']
    out = {}
    for name in ORDER:
        x = raw[name]
        out[name] = dict(name=name,
            size=round(float(x['archive_GB']) * 1_000_000_000),
            etag=x['ETag'], url=x['source_url'], shards=int(x['DB_shards']),
            recordings=int(x['recordings']))
    return out


EXPECTED = load_expected()


def paths(name):
    filename = EXPECTED[name]['url'].rsplit('/', 1)[-1]
    final = ZIPS / filename
    return final, Path(str(final) + '.part')


def save_state():
    serial = {}
    for n, s in states.items():
        serial[n] = {k: v for k, v in s.items() if k not in ('popen',)}
        if isinstance(serial[n].get('next_attempt'), float):
            serial[n]['next_attempt_iso'] = dt.datetime.fromtimestamp(serial[n]['next_attempt']).astimezone().isoformat()
    tmp = Path(str(STATE_FILE) + '.tmp')
    tmp.write_text(json.dumps(serial, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    os.replace(tmp, STATE_FILE)


def hard_stop(name, reason):
    states[name]['status'] = 'hard_stopped'
    states[name]['reason'] = reason
    states[name]['ended'] = now()
    event('OBJECT_HARD_STOP', f'{name} {reason}')
    report(''); report(f'### {name} true stop condition'); report('')
    report(f'- Time: {now()}'); report(f'- Reason: {reason}')
    report('- This object was stopped without deletion; other objects continue.')
    save_state()


def parse_headers(path):
    text = path.read_text(encoding='latin-1', errors='replace')
    codes = re.findall(r'^HTTP/\S+\s+(\d+)', text, re.M)
    lengths = re.findall(r'^content-length:\s*(\d+)\s*$', text, re.I | re.M)
    etags = re.findall(r'^etag:\s*(.*?)\s*$', text, re.I | re.M)
    return (int(codes[-1]) if codes else None,
            int(lengths[-1]) if lengths else None,
            etags[-1].strip().rstrip('\r') if etags else None)


def head_check(name, attempt):
    x = EXPECTED[name]
    headers = MAN / f'{name}.resume_attempt_{attempt:02d}.head.txt'
    with open(headers, 'wb') as h:
        p = run_low(['curl', '--head', '--location', '--silent', '--show-error',
                     '--dump-header', '-', '--output', '/dev/null', '--max-time', '180', x['url']],
                    stdout=h, stderr=subprocess.PIPE)
    status, length, etag = parse_headers(headers)
    if status in (401, 403): return 'hard', f'HEAD HTTP {status}; authentication required'
    if status is not None and 500 <= status <= 599: return 'retry', f'HEAD HTTP {status}'
    if p.returncode: return 'retry', f'HEAD curl exit {p.returncode}: {p.stderr.decode(errors="replace").strip()}'
    if status != 200: return 'hard', f'HEAD unexpected HTTP {status}'
    if length != x['size']: return 'hard', f'Content-Length changed: {length} != {x["size"]}'
    if etag != x['etag']: return 'hard', f'ETag changed: {etag!r} != {x["etag"]!r}'
    free = shutil.disk_usage('/mnt/disk1').free
    required = x['size'] + TB
    if free < required: return 'hard', f'insufficient disk: {free} < {required}'
    event('RESUME_HEAD_OK', f'{name} attempt={attempt} bytes={length} etag={etag} free={free}')
    return 'ok', ''


def schedule_retry(name, reason):
    s = states[name]
    if s['retries'] >= MAX_RETRIES:
        hard_stop(name, f'retry limit exhausted after {MAX_RETRIES} retries; last error: {reason}')
        return
    s['retries'] += 1
    delay = min(60 * (2 ** (s['retries'] - 1)), 900)
    s['status'] = 'waiting_retry'; s['reason'] = reason
    s['next_attempt'] = time.time() + delay
    event('OBJECT_RETRY_SCHEDULED', f'{name} retry={s["retries"]}/{MAX_RETRIES} delay={delay}s reason={reason}')
    save_state()


def launch(name):
    s = states[name]
    attempt = s['attempts'] + 1
    s['attempts'] = attempt
    kind, reason = head_check(name, attempt)
    if kind == 'hard': hard_stop(name, reason); return False
    if kind == 'retry': schedule_retry(name, reason); return False
    final, part = paths(name)
    if final.exists():
        hard_stop(name, f'final file already exists unexpectedly: {final}'); return False
    prior = part.stat().st_size if part.exists() else 0
    if prior > EXPECTED[name]['size']:
        hard_stop(name, f'.part larger than expected: {prior} > {EXPECTED[name]["size"]}'); return False
    stats = MAN / f'{name}.resume_attempt_{attempt:02d}.curl_stats.txt'
    stderr = MAN / f'{name}.resume_attempt_{attempt:02d}.curl_stderr.txt'
    sf = open(stats, 'wb'); ef = open(stderr, 'wb')
    cmd = ['nice', '-n', '19', 'ionice', '-c3', 'curl', '--fail', '--location',
           '--continue-at', '-', '--output', str(part), '--silent', '--show-error',
           '--write-out', 'http_code=%{http_code}\nsize_download=%{size_download}\ntime_total=%{time_total}\nspeed_download=%{speed_download}\n',
           EXPECTED[name]['url']]
    p = subprocess.Popen(cmd, stdout=sf, stderr=ef, start_new_session=True)
    sf.close(); ef.close()
    s.update(status='downloading', attempts=attempt, pid=p.pid, reason='',
             attempt_started=now(), prior_bytes=prior)
    active[name] = dict(popen=p, stats=stats, stderr=stderr)
    append(PIDS, f'{name}\t{p.pid}\t{s["attempt_started"]}\t\tresume_attempt_{attempt}\n')
    event('RESUME_DOWNLOAD_START', f'{name} attempt={attempt} pid={p.pid} prior_bytes={prior}')
    save_state(); return True


def multipart_parameters(etag, size):
    raw = etag.strip('"')
    if '-' not in raw: return None
    digest, count_s = raw.rsplit('-', 1)
    count = int(count_s)
    candidates = [5*1024*1024] + [2**p * 1024 * 1024 for p in range(3, 13)]
    matches = [c for c in candidates if math.ceil(size / c) == count]
    if len(matches) != 1:
        return None
    return digest.lower(), count, matches[0]


def compute_multipart_etag(path, chunk_size):
    digests = []
    with open(path, 'rb', buffering=0) as f:
        while True:
            block = f.read(chunk_size)
            if not block: break
            digests.append(hashlib.md5(block).digest())
    return hashlib.md5(b''.join(digests)).hexdigest() + f'-{len(digests)}'


def validate(name):
    x = EXPECTED[name]; final, part = paths(name)
    if part.stat().st_size != x['size']:
        return False, f'full-size check failed: {part.stat().st_size} != {x["size"]}'
    params = multipart_parameters(x['etag'], x['size'])
    if params is None:
        return False, f'cannot uniquely infer multipart size from ETag {x["etag"]}'
    expected_digest, expected_parts, chunk = params
    actual_etag = compute_multipart_etag(part, chunk)
    expected_etag = x['etag'].strip('"').lower()
    event('S3_ETAG_CALCULATED', f'{name} chunk={chunk} parts={expected_parts} actual={actual_etag}')
    if actual_etag != expected_etag:
        return False, f'S3 multipart ETag mismatch: {actual_etag} != {expected_etag}'
    sha = sha256_file(part)
    listing = MAN / f'{name}.unzip-l.txt'
    with open(listing, 'wb') as f:
        p = run_low(['unzip', '-l', str(part)], stdout=f, stderr=subprocess.STDOUT)
    if p.returncode: return False, f'unzip -l failed with exit {p.returncode}'
    lines = listing.read_text(encoding='utf-8', errors='surrogateescape').splitlines()
    members = []
    for line in lines:
        m = re.match(r'^\s*\d+\s+\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2}\s+(.*)$', line)
        if m: members.append(m.group(1))
    dbs = [Path(m).name for m in members if m.endswith('.db')]
    recs = {re.sub(r'_\d+_\d+\.db$', '', n) for n in dbs}
    if len(dbs) != x['shards']: return False, f'DB count mismatch {len(dbs)} != {x["shards"]}'
    if len(recs) != x['recordings']: return False, f'recording count mismatch {len(recs)} != {x["recordings"]}'
    if final.exists(): return False, 'final file appeared before rename'
    os.rename(part, final)
    append(SHA_FILE, f'{sha}  {final}\n')
    report(''); report(f'### {name} resilient completion'); report('')
    report(f'- Bytes: {x["size"]}')
    report(f'- S3 multipart ETag: `{actual_etag}` (matched; chunk {chunk} bytes, {expected_parts} parts)')
    report(f'- SHA256: `{sha}`')
    report(f'- DB members: {len(dbs)} / {x["shards"]}; recordings: {len(recs)} / {x["recordings"]}')
    report(f'- Completed: {now()}')
    return True, f'sha256={sha} etag={actual_etag}'


def handle_curl_exit(name, rc):
    s = states[name]; x = EXPECTED[name]; final, part = paths(name)
    stats_path = active[name]['stats']; stderr_path = active[name]['stderr']
    stats = stats_path.read_text(errors='replace') if stats_path.exists() else ''
    err = stderr_path.read_text(errors='replace').strip() if stderr_path.exists() else ''
    m = re.findall(r'^http_code=(\d+)', stats, re.M)
    http = int(m[-1]) if m else None
    size = part.stat().st_size if part.exists() else 0
    append(PIDS, f'{name}\t{s["pid"]}\t{s["attempt_started"]}\t{now()}\t{rc}\n')
    event('RESUME_ATTEMPT_END', f'{name} attempt={s["attempts"]} rc={rc} http={http} bytes={size} stderr={err!r}')
    if s['attempts'] == 1:
        report(''); report(f'### {name} first resume attempt'); report('')
        report(f'- Start/end: {s["attempt_started"]} / {now()}')
        report(f'- curl exit: {rc}; HTTP: {http}; bytes now: {size}/{x["size"]}')
        report(f'- Result: {"reached full size" if size == x["size"] else "interrupted; retry policy applies"}')
        if err: report(f'- stderr: `{err}`')
    if size == x['size']:
        s['status'] = 'validating'; s['reason'] = ''; save_state()
        return 'validate'
    if size > x['size']:
        hard_stop(name, f'.part exceeds expected size after attempt: {size} > {x["size"]}'); return None
    if http in (401, 403):
        hard_stop(name, f'HTTP {http}; authentication required'); return None
    if http is not None and 400 <= http <= 499:
        hard_stop(name, f'non-retryable HTTP {http}'); return None
    reason = f'incomplete transfer rc={rc} http={http} bytes={size}/{x["size"]}'
    if err: reason += f' stderr={err}'
    schedule_retry(name, reason); return None


def main():
    report(''); report('## Resilient resume authorization'); report('')
    report(f'- Started: {now()}')
    report('- Diagnosis: Boston ended with curl exit 56: `OpenSSL SSL_read: Connection reset by peer, errno 104`; HTTP was 200 and only 5,977,053,733 of 38,161,149,300 bytes were present. This is a retryable transport interruption.')
    report('- Audit note: the prior adopted-process manager recorded exit 0 because it could not obtain the orphaned curl return code; curl stderr is authoritative and shows exit 56.')
    report('- Retry policy: up to 20 automatic retries per object; delays 1, 2, 4, 8, then 15 minutes capped; HEAD/ETag/Content-Length and disk threshold checked before every attempt.')
    report('- True stops are isolated per object; other objects continue. Four single-connection downloads are maintained. All download/hash/list operations use nice 19 and idle I/O priority.')
    report('- Full-file validation adds locally calculated S3 multipart ETag before final rename.')
    event('RESILIENT_MANAGER_START', 'concurrency=4 max_retries=20')
    for n in ORDER:
        final, part = paths(n)
        status = 'complete' if final.exists() else 'queued'
        states[n] = dict(status=status, retries=0, attempts=0, next_attempt=0.0,
                         reason='', existing_part_bytes=part.stat().st_size if part.exists() else 0)
    save_state()
    executor = concurrent.futures.ThreadPoolExecutor(max_workers=1)
    validations = {}
    while True:
        for name, item in list(active.items()):
            rc = item['popen'].poll()
            if rc is None: continue
            action = handle_curl_exit(name, rc)
            del active[name]
            if action == 'validate':
                validations[executor.submit(validate, name)] = name
        for fut, name in list(validations.items()):
            if not fut.done(): continue
            try: ok, detail = fut.result()
            except Exception as e: ok, detail = False, f'validation exception: {type(e).__name__}: {e}'
            del validations[fut]
            if ok:
                states[name]['status'] = 'complete'; states[name]['reason'] = detail; states[name]['ended'] = now()
                event('OBJECT_VERIFIED_COMPLETE', f'{name} {detail}')
            else:
                hard_stop(name, detail)
            save_state()
        available = MAX_CONCURRENT - len(active)
        if available > 0:
            for name in ORDER:
                if available <= 0: break
                s = states[name]
                if s['status'] not in ('queued', 'waiting_retry'): continue
                if s['status'] == 'waiting_retry' and time.time() < s['next_attempt']: continue
                if launch(name): available -= 1
        terminal = all(s['status'] in ('complete', 'hard_stopped') for s in states.values())
        if terminal and not active and not validations: break
        time.sleep(10)
    failures = [n for n, s in states.items() if s['status'] == 'hard_stopped']
    report(''); report('## Resilient manager final status'); report('')
    report(f'- Ended: {now()}')
    report(f'- Completed objects: {sum(s["status"] == "complete" for s in states.values())}/11')
    report(f'- Hard-stopped objects: {", ".join(failures) if failures else "none"}')
    event('RESILIENT_MANAGER_END', f'failures={failures}')
    with open(str(REPORT) + '.sha256', 'w') as f:
        subprocess.run(['sha256sum', str(REPORT)], stdout=f)
    executor.shutdown()


if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        event('RESILIENT_MANAGER_FATAL', f'{type(e).__name__}: {e}')
        report(''); report('## Resilient manager fatal stop'); report('')
        report(f'- Time: {now()}'); report(f'- Error: {type(e).__name__}: {e}')
        for name, item in active.items():
            p = item['popen']
            if p.poll() is None:
                try: p.terminate()
                except Exception: pass
        raise
