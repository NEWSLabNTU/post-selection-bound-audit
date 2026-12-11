"""CL667 final integrity record, r2 (supersedes s90_final_integrity.py 9641db5a for the rerun; the r1 output is kept).

Reason for r2 (discipline v4 E): r1 item '#116 request.txt == s01 script bytes' compared raw bytes. The diagnostic
records/s91_diag_request_bytes_run1.txt shows ssh_log.py writes request.txt with Path.write_text, which on Windows turns each of
the 57 LF into CRLF (2,758 vs 2,701 bytes); with CRLF -> LF the bytes are equal, and meta.json's request_sha256 (computed over the
sent text) equals the script digest. r2 compares request.txt after CRLF -> LF. No item removed, all expected values unchanged.

  1  plan and scripts unchanged since records/plan_and_script_shas_before_real_run.txt (written before the 241 read)
  2  ssh_log call #116: rc 0, request digest == s01 script digest, records/s01_out_run1.txt == wrapper stdout + trailer line
  3  field names of the exclusion rows and of the index rows as projected on 241 (distinct sets, with row counts)
usage: python -I -B s90_final_integrity_r2.py <new output file>
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
LOGDIR = HERE.parent/'phase_b'/'ssh_log'/'0116_10.4.42.241'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
lines, verdicts = [], []


def emit(text):
    lines.append(text)
    print(text)


def check(name, observed, expected):
    ok = observed == expected
    verdicts.append(ok)
    emit('%s | observed %s | expected %s | %s' % (name, observed, expected, 'MATCH' if ok else 'DIFFERS'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


for row in (HERE/'records'/'plan_and_script_shas_before_real_run.txt').read_text(encoding='utf-8').splitlines():
    digest, name = row.split(maxsplit=1)
    name = name.lstrip('*')
    check('unchanged since pre-run record: %s' % name, sha(HERE/name), digest)

meta = json.loads((LOGDIR/'meta.json').read_text(encoding='utf-8'))
check('#116 rc', meta['rc'], 0)
check('#116 host', meta['host'], '10.4.42.241')
check('#116 request sha256 == s01 script sha256', meta['request_sha256'], sha(HERE/'s01_read_three_files_241.sh'))
check('#116 request.txt (CRLF -> LF, written in Windows text mode) == s01 script bytes',
      (LOGDIR/'request.txt').read_bytes().replace(b'\r\n', b'\n') == (HERE/'s01_read_three_files_241.sh').read_bytes(), True)
check('#116 stdout sha256 recorded in meta', sha(LOGDIR/'stdout.txt'), meta['stdout_sha256'])
check('#116 stderr empty', (LOGDIR/'stderr.txt').read_bytes(), b'')
stdout = (LOGDIR/'stdout.txt').read_bytes().decode('utf-8')
copy = (HERE/'records'/'s01_out_run1.txt').read_text(encoding='utf-8')
trailer = '\n[ssh_log] #%d host=%s rc=%s\n' % (meta['n'], meta['host'], meta['rc'])
check('records/s01_out_run1.txt == wrapper stdout + trailer', copy.replace('\r\n', '\n') == stdout.replace('\r\n', '\n') + trailer, True)
emit('#116 start %s end %s; stdout lines %d, bytes %d' % (meta['start'], meta['end'], stdout.count('\n'), len(stdout.encode('utf-8'))))

key_sets = {}
for raw in copy.splitlines():
    tag, _, body = raw.partition(' ')
    if tag in ('CL667_W', 'CL667_X'):
        key_sets.setdefault(tag, {}).setdefault(json.dumps(json.loads(body)['keys']), 0)
        key_sets[tag][json.dumps(json.loads(body)['keys'])] += 1
for tag, sets in key_sets.items():
    emit('field-name sets in %s rows: %s' % (tag, json.dumps(sets, ensure_ascii=False)))
emit('ALL MATCH: %s (%d comparisons)' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
