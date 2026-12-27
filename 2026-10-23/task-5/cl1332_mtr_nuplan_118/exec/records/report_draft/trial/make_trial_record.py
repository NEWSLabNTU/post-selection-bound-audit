"""MADE-UP end record for a dry run of build_report.py.  No number of the certificate or of the full comparisons in it is a measurement."""
import json, re
from pathlib import Path
R = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records')
t = (R / 's07_all_watch_01.txt').read_text(encoding='utf-8')
res = re.search(r'(?m)^RESULT .+$', t).group(0)
back = re.search(r'(?m)^READBACK PASS .+$', t).group(0)
full = [json.loads(x[5:]) for x in (R / 's07_full_compare_start_01.txt').read_text(encoding='utf-8').split('\n') if x.startswith('FULL ')][0]
t = t.replace('== read-back\n', res.replace('prod_formal_s07', 'prod_certificate_s07').replace('"seconds": 12637.0', '"seconds": 99999.0') + '\nrc 0\n== read-back\n')
t = t.replace('start prod_certificate_s07 waits 0 failures 0\n', 'start prod_certificate_s07 waits 0 failures 0\n2026-12-24T03:00:00+08:00 end prod_certificate_s07 rc 0\n2026-12-24T03:00:00+08:00 CHAIN_COMPLETE\n')
t = t.replace(back, back + '\n' + back.replace('"packing": "formal"', '"packing": "certificate"'))
for s in ('07', '06'):
    d = dict(full, name='formal_vs_certificate_s' + s, actions=2563170, windows=2915)
    t = t.replace('== full comparison %s\n' % s, '== full comparison %s\nx full start\nFULL %s\nNAMED_VALUES 3 of 3 hold []\nx FULL_EXIT 0\n' % (s, json.dumps(d, sort_keys=True)))
with open(Path(__file__).parent / 'MADE_UP_end_record.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
