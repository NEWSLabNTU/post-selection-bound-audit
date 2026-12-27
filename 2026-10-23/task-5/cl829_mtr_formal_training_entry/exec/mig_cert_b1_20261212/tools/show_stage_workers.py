"""Per-worker timing of one stage of a mig_cert run.  usage: python -B show_stage_workers.py RUN_DIR STAGE"""
import json, sys
from pathlib import Path
ctl = Path(sys.argv[1]) / 'ctl'
st = json.loads((ctl / ('stage_%s.json' % sys.argv[2])).read_text(encoding='utf-8'))
for p in sorted(ctl.glob('done_%s_w*.json' % sys.argv[2])):
    r = json.loads(p.read_text(encoding='utf-8'))
    for q in r['parts']:
        print('w%02d %s rows %d begin+%.3f last_fwd+%.3f write_end+%.3f edit %.2f fwd %.2f write %.2f' % (
            r['index'], q['packing'], q['rows_done'], q['t_begin'] - st['start_unix'], q['t_last_forward'] - st['start_unix'],
            q['t_write_end'] - st['start_unix'], q['edit_s'], q['forward_s'], q['write_s']))
