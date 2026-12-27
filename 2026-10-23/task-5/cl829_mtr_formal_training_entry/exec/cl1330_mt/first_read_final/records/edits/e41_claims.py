"""Edit 41: claims of the watch instruction after e39 and its new text."""
from pathlib import Path
R = Path(__file__).resolve().parents[2]
p = R / 'make_delivery42.py'; t = p.read_text('utf-8')
a = "C09=('line', RUL, '算同一次访问'), N01=('nocode', '分级说明')"
assert t.count(a) == 1
t = t.replace(a, "C09=('line', RUL, '算同一次访问'), C10=('sha', R / 'code/seed41.py'), C11=('sha', R / 'code/parent41.py'),\n        C12=('line', LOG, 'CL1005-WOMD-multi-object-single-read\", \"mode\": \"real\"'), C13=('line', LOG, 'CL1005-WOMD-multi-object-single-read\", \"start_line_sha256\"'), N01=('nocode', '分级说明')")
a = "RUL, SITE, C = "
assert t.count(a) == 1
t = t.replace(a, "LOG = T5 / 'cl250_womd_eval_ledger_forward/WOMD_EVAL_TRUTH_ACCESS_LOG.md'\n" + a)
p.write_text(t, 'utf-8', newline='\n')
