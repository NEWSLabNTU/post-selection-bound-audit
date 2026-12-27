"""C-only contents that do not look like the state of a made-up run or like made-up data."""
import re
from collections import defaultdict
import common_lost as K
BAD = re.compile(r'\\(admin|orders|issue(_\d+)?|index|ledgers|inputs|labels\\converted|converted|bound|records_\d+|aggregate|h|wd|vt|bin|proc|private|done_order|done|store|markers|home|shared|files|joint\w*|mut\w*|copies|flags\w*|proj_swap\w*|acted\w*|refA|refB|refC|gate_\w+|cases|reserved|certificate|formal|code|wrong|t5)\\', re.I)
N = re.compile(r'\\((START|EXIT|STATE|HOLD|CHECK|ORDER|HANDED|JOINT|PRELABEL|ACCESS|STORE|RELEASE|ASKED|LOOSE|MTR_[FC]_|C_|F_|C$|F$|root\.USED|other\.USED|receipts\.json|parts\.json|fix\.json|subst\d*\.json|ref\d+\.json|test_only\.json|finished\.json|\d+\.json|release\.json|generated\.json|generated)[^\\]*)$')
g = defaultdict(list)
for l in (K.H / 'only.tsv').read_text('utf-8', 'surrogatepass').split('\n'):
    if not l: continue
    h, b, n, p = l.split('\t')
    if p.endswith(('.pkl', '.pid', '.task', '.pins', '.once')) or BAD.search('\\' + p) or N.search('\\' + p): continue
    g[re.sub(r'\d+', '#', p)].append((p, b))
print(len(g))
for k, v in sorted(g.items()): print(len(v), v[0][1], v[0][0])
