"""One plan of a few hand-made states: a registered record whose log line is torn, named by a good STATE; then nothing else, or one of the two damaged. Usage: minimal.py <out folder>"""
import json
import sys
from pathlib import Path

from lib import REG
OK, C = {a: 'ok' for a in REG}, dict(C='ok', C_product='ok', C_profile='ok')
out = Path(sys.argv[1])
out.mkdir()
one = lambda i, arms, **k: dict(dict(id=i, gate='p', spare='none', unl=True, rc=None, states='last', stages=[dict(arms=arms, C=C, fin='main', made=False)]), **k)
two = dict(OK, F_gain='ok', F_pick='ok')
rows = [one('all well', two), one('F_gain damaged alone', dict(two, F_gain='dmg')), one('log line of F_statistics torn', dict(two, F_statistics='unlogged')),
        one('log line of F_statistics torn, F_gain damaged', dict(two, F_statistics='unlogged', F_gain='dmg')), one('log line of F_statistics torn, F_pick gone', dict(two, F_statistics='unlogged', F_pick='gone')),
        one('log line of F_statistics torn, F_gain torn too', dict(two, F_statistics='unlogged', F_gain='unlogged'))]
(out / 'base.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in rows), newline='\n')
