"""CL674 final integrity record:
  1  files listed in records/plan_and_script_shas_before_real_run.txt unchanged since then (written before the 241 reads)
  2  ssh_log calls #117 (s01) and #118 (s02): rc 0, host, request digest == script digest, request.txt == script bytes after
     CRLF -> LF (ssh_log.py writes request.txt with Path.write_text, Windows text mode; known from CL667 records/s91), stdout digest
     == meta, stderr empty, records copy == wrapper stdout + trailer line
  3  digests of the files added after the plan (r2 builder, diagnostic, s02, table, assembler, this script, rulings)
usage: python -I -B s90_final_integrity.py <new output file>
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE.parent/'phase_b'/'ssh_log'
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

for number, script, copy in ((117, 's01_list_scene_stores_241.sh', 's01_out_run1.txt'), (118, 's02_list_shard_00008_241.sh', 's02_out_run1.txt')):
    folder = LOG/('%04d_10.4.42.241' % number)
    meta = json.loads((folder/'meta.json').read_text(encoding='utf-8'))
    check('#%d rc' % number, meta['rc'], 0)
    check('#%d host' % number, meta['host'], '10.4.42.241')
    check('#%d request sha256 == %s' % (number, script), meta['request_sha256'], sha(HERE/script))
    check('#%d request.txt (CRLF -> LF) == %s bytes' % (number, script),
          (folder/'request.txt').read_bytes().replace(b'\r\n', b'\n') == (HERE/script).read_bytes(), True)
    check('#%d stdout sha256 == meta' % number, sha(folder/'stdout.txt'), meta['stdout_sha256'])
    check('#%d stderr empty' % number, (folder/'stderr.txt').read_bytes(), b'')
    stdout = (folder/'stdout.txt').read_bytes().decode('utf-8')
    trailer = '\n[ssh_log] #%d host=%s rc=%s\n' % (meta['n'], meta['host'], meta['rc'])
    check('records/%s == wrapper stdout + trailer' % copy,
          (HERE/'records'/copy).read_text(encoding='utf-8').replace('\r\n', '\n') == stdout.replace('\r\n', '\n') + trailer, True)
    emit('#%d start %s end %s' % (number, meta['start'], meta['end']))

for name in ('build_expected_r2.py', 'diag_v1_names.py', 's02_list_shard_00008_241.sh', 'make_v1_table.py', 'assemble_report.py',
             's90_final_integrity.py', 'RULING_2026-11-27_cl674_v1_rerun.md', 'report_body_cl674.md'):
    emit('added after the plan: %s %s' % (sha(HERE/name), name))
emit('ALL MATCH: %s (%d comparisons)' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
