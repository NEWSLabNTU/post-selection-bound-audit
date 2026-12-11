"""Offline reconciliation of this turn's three SSH receipts; never sends commands."""
from pathlib import Path
from hashlib import sha256
import json
import re

task = Path(__file__).resolve().parents[1]
root = task.parent
calls = (
    ('cl131_post_seed2_tools/phase_b/ssh_log/3550_10.4.42.241', 's02_survey_241.sh'),
    ('cl471_wayformer_training/remote/ssh142_log/0262_10.2.15.142', 's02_survey_142.sh'),
    ('cl131_post_seed2_tools/phase_b/ssh_log/3551_10.4.42.241', None),
)
for relative, survey in calls:
    directory = root / relative
    meta = json.loads((directory / 'meta.json').read_bytes())
    print('SSH', relative, 'expected rc 0, observed', meta['rc'], meta['start'], meta['end'])
    assert meta['rc'] == 0
    for field, filename in [('request','request.txt'), ('stdout','stdout.txt'), ('stderr','stderr.txt')]:
        data = (directory / filename).read_bytes()
        if field == 'request':
            data = data.replace(b'\r\n', b'\n')
        observed = sha256(data).hexdigest()
        expected = meta[field+'_sha256']
        print(field, 'expected', expected, 'observed', observed)
        assert observed == expected
    request = (directory / 'request.txt').read_text(encoding='utf-8').strip()
    if survey:
        assert request == (task/'exec'/survey).read_text(encoding='utf-8').strip()
    else:
        assert request == 'umask 077 && mkdir /home/thsxw/cl812_s06_rehearsal_01 && stat -c "%n %a %U" /home/thsxw/cl812_s06_rehearsal_01'
    print('destructive commands expected [] observed', re.findall(r'\b(?:rm|rmdir|mv|kill|pkill|sudo|rsync|scp)\b', request))
    lines = (directory/'stdout.txt').read_text(encoding='utf-8').splitlines()
    for n, line in enumerate(lines, 1):
        if line.startswith(('2026-', '/dev/', 'writable ', 'GUARD ', 'LEDGER ', 'PAIR_INDEX ', 'PAIR_SHARD ', 'TRAIN_STATE ', '/home/thsxw/cl812')):
            print('stdout', n, line)
