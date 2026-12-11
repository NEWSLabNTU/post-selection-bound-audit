"""CL667 final integrity record (before writing the report):
  1  plan and scripts unchanged since records/plan_and_script_shas_before_real_run.txt (written before the 241 read)
  2  ssh_log call #116: rc 0, request digest == s01 script digest, records/s01_out_run1.txt == wrapper stdout + trailer line
  3  field names of the exclusion rows and of the index rows as projected on 241 (distinct sets, with row counts)
usage: python -I -B s90_final_integrity.py <new output file>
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
check('#116 request.txt == s01 script bytes', (LOGDIR/'request.txt').read_bytes() == (HERE/'s01_read_three_files_241.sh').read_bytes(), True)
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
