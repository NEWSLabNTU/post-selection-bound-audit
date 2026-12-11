nvidia-smi -i 1 --query-gpu=uuid,memory.used --format=csv
date -u +%Y-%m-%dT%H:%M:%SZ
/usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
import hashlib, json, sys
root = Path('/tmp3/thsxw_mtr_formal')
name = 'cl829-mtr-nuplan-s20261006-a0002'
job = root / 'control/cl829-mtr-nuplan-s20261006' / ('runner-' + name)
out = root / 'runs' / name
nas = Path('/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006')
res, bad = {}, []
term = job / 'terminal.json'
if term.is_file():
    res['terminal'] = json.loads(term.read_bytes())
    if res['terminal'].get('rc') != 0:
        bad.append('terminal rc %r' % res['terminal'].get('rc'))
else:
    bad.append('terminal.json absent')
boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
for n in ('runner', 'training'):
    p = job / (n + '.json')
    if not p.is_file():
        bad.append(n + '.json absent')
        continue
    fact = json.loads(p.read_bytes())
    live = False
    try:
        st = Path('/proc', str(fact['pid']), 'stat').read_text().rsplit(')', 1)[1].split()
        live = st[0] != 'Z' and st[19] == fact['start_ticks'] and boot == fact['boot_id']
    except FileNotFoundError:
        pass
    res[n + '_pid'] = fact['pid']
    res[n + '_live'] = live
    if live:
        bad.append(n + ' process still live')
ends = sorted(out.glob('runs/*/run_end_record.json'))
res['end_record_paths'] = [str(p) for p in ends]
if len(ends) == 1:
    res['end_record'] = json.loads(ends[0].read_bytes())
    res['end_record_sha256'] = hashlib.sha256(ends[0].read_bytes()).hexdigest()
else:
    bad.append('run_end_record count %d' % len(ends))
lineage = out / 'RUN_LINEAGE.jsonl'
rows = []
for line in lineage.read_bytes().splitlines():
    try:
        row = json.loads(line)
    except ValueError:
        continue
    if row.get('kind') == 'checkpoint_complete':
        rows.append(row)
res['lineage_sha256'] = hashlib.sha256(lineage.read_bytes()).hexdigest()
epochs = [r['epoch'] for r in rows]
res['completed_epochs'] = len(epochs)
if epochs != list(range(1, 41)):
    bad.append('checkpoint_complete epochs are not 1..40: last %r' % epochs[-3:])
pubs = []
for r in rows:
    src = Path(r['checkpoint_path'])
    dst = nas / (src.name + '.replica')
    rec = [Path(str(src) + '.tensor_digests.json'), Path(str(dst) + '.tensor_digests.json')]
    shas = [hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None for p in rec]
    ok = src.is_file() and dst.is_file() and None not in shas and shas[0] == shas[1]
    pubs.append({'epoch': r['epoch'], 'ok': ok, 'receipt_sha256': shas[0]})
    if not ok:
        bad.append('publication epoch %s incomplete' % r['epoch'])
res['publications_ok'] = sum(1 for p in pubs if p['ok'])
if rows:
    last = rows[-1]
    src = Path(last['checkpoint_path'])
    res['epoch_last'] = {'lineage_row': last, 'source_bytes': src.stat().st_size if src.is_file() else None,
                         'replica': str(nas / (src.name + '.replica')), 'receipts': pubs[-1]}
print('ADM06 ' + json.dumps(res, sort_keys=True))
print('ADM06_BAD ' + json.dumps(bad))
sys.exit(1 if bad else 0)
PY
echo "ADM06_RC $?"
