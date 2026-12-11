"""Fills STAGE_B3_REPORT.md from stage_b3/evidence (the one B-3 SSH): control-dir file table, the ACCEPTANCE record
text, the evidence SHA table, the product stat listing.  Asserts the cross-checks the report states: local unpacked
SHAs = server SHAs; the record's bound SHAs = the collected files; the local register line = the server record;
ledger_after row = the row accept_residual read; product listing before = after."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
EV = HERE / 'evidence'
FILES = EV / 'files'
REPORT = HERE / 'STAGE_B3_REPORT.md'
REGISTER = HERE.parents[1] / 'cl74_contract_revision/ACCEPTANCE_LEDGER.jsonl'
CONTROL = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial'
TOKEN = 'b7e7505aaaf54087aa1aa77c625496bf'


def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    rows = [json.loads(l) for l in (EV / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    R = {}
    for r in rows:
        R.setdefault(r['kind'], r)
    files = R['control_files']['files']
    by_rel = {}
    table = ['| 控制目录内路径 | 字节 | mode | SHA-256 |', '|---|---:|---|---|']
    for f in files:
        rel = f['path'][len(CONTROL) + 1:]
        local = FILES / rel
        assert local.is_file() and sha(local) == f['sha256'], rel
        by_rel[rel] = f['sha256']
        table.append('| `%s` | %s | %s | `%s` |' % (rel, format(f['size'], ','), f['mode'], f['sha256']))
    rec_path = FILES / 'acceptance' / ('ACCEPTANCE_%s.json' % TOKEN)
    rec_text = rec_path.read_text(encoding='utf-8')
    rec = json.loads(rec_text)
    run = next(k.split('/')[2] for k in by_rel if k.startswith('acceptance/%s/run-1' % TOKEN))
    base = 'acceptance/%s/%s/' % (TOKEN, run)
    assert sha(rec_path) == 'e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d'
    assert rec['report_sha256'] == by_rel[base + 'ACCEPT_RESIDUAL_REPORT.json']
    assert rec['verification_report_sha256'] == by_rel[base + 'verification.json']
    assert rec['expected_set_sha256'] == by_rel[base + 'expected_set.json']
    lines = REGISTER.read_text(encoding='utf-8').splitlines()
    assert len(lines) == 1 and json.loads(lines[0]) == rec
    assert hashlib.sha256((lines[0] + '\n').encode('utf-8')).hexdigest() == '5645758136ac7e27fccc542969e2c5ec5aa616f95615430e93d9d72db5a8c500'
    assert R['ledger_after']['token_rows'] == [rec['ledger_row_at_acceptance']]
    pf, ws = R['preflight'], R['write_scope']
    assert pf['product_listing_before'] == ws['product_listing_after'] and ws['ok'] is True
    assert '```' not in rec_text
    ev = ['| 文件 | 字节 | SHA-256 |', '|---|---:|---|']
    for p in sorted(EV.iterdir()):
        if p.is_file():
            ev.append('| `stage_b3\\evidence\\%s` | %s | `%s` |' % (p.name, format(p.stat().st_size, ','), sha(p)))
    for name in ('remote_stage_b3.py', 'run_stage_b3.py', 'rehearse_stage_b3_wsl.py', 'rehearse_stage_b3_wsl.out.json',
                 'B3_PREP.md', 'run_stage_b3.console.txt', 'fill_stage_b3_report.py'):
        p = HERE / name
        ev.append('| `stage_b3\\%s` | %s | `%s` |' % (name, format(p.stat().st_size, ','), sha(p)))
    ev.append('| `cl74_contract_revision\\ACCEPTANCE_LEDGER.jsonl` | %s | `%s` |' % (format(REGISTER.stat().st_size, ','), sha(REGISTER)))
    prod = ['| 文件 | 字节 | mode | mtime_ns |', '|---|---:|---|---:|']
    for n, v in pf['product_listing_before'].items():
        prod.append('| `%s` | %s | %s | %d |' % (n, format(v['size'], ','), v['mode'], v['mtime_ns']))
    text = REPORT.read_text(encoding='utf-8')
    for mark, value in (('<!-- CONTROL_FILES -->', '\n'.join(table)), ('<!-- ACCEPTANCE -->', '```json\n' + rec_text.rstrip('\n') + '\n```'),
                        ('<!-- EVIDENCE -->', '\n'.join(ev)), ('<!-- PRODUCT -->', '\n'.join(prod))):
        assert text.count(mark) == 1, mark
        text = text.replace(mark, value)
    REPORT.write_text(text, encoding='utf-8')
    print(json.dumps({'report': str(REPORT), 'sha256': sha(REPORT), 'control_files': len(files)}))


if __name__ == '__main__':
    main()
