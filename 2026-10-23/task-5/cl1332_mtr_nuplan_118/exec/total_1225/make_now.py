# -*- coding: utf-8 -*-
"""FILL_EXTRA.json: the state of 08's certificate ledger at delivery, from one look at 118.  usage: make_now.py LOOK_SUFFIX"""
import datetime as D
import json
import re
import sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / 'scoring_prelaunch'))
from doclib import R, T5, lines  # noqa: E402
p = R / ('score_gates_lookc_%s.txt' % sys.argv[1])
t = lines(p)
seen = D.datetime.fromisoformat([m.group(0) for x in t for m in [re.match(r'^2026-12-26T\d\d:\d\d:\d\d\+08:00$', x)] if m][0])
assert not any('end prod_certificate_s08' in x for x in t), 'it has ended: write another sentence'
assert any(x == '0 total' for x in t) and 'FORMAL_END_READ' in t                      # both error files empty
last = [json.loads(x) for x in t if x.startswith('{"event": "progress"')][-1]
assert last['of'] == 2915 and last['actions'] < 2563170
rate = last['actions'] / last['since_go_s']
left = (2563170 - last['actions']) / rate - (seen.timestamp() - last['unix'])
end = seen + D.timedelta(seconds=left)
text = '{h:02d}:{m:02d} 看时已算 {n:,} 个动作，占 {s:d}%，没有报错 [C84]。照这个速度，26 日 {e} 前后跑完 [N03]；随后自动接回读、全量比较和查因。'.format(h=seen.hour, m=seen.minute, n=last['actions'], s=int(100 * last['actions'] / 2563170), e='%02d:%02d' % (end.hour, 30 * (end.minute // 30)))
claim = ['C84', 'output', str(p.resolve().relative_to(T5.resolve())).replace('\\', '/'), r'^."event": "progress", .*"actions": %d, ' % last['actions'], 1]
(H / 'FILL_EXTRA.json').write_bytes((json.dumps({'S08_NOW': text, '_claims_report': [claim]}, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
print(text, claim, 'rate %.1f per second, end %s' % (rate, end))
