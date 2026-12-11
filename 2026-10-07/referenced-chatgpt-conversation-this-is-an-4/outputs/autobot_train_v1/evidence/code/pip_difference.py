import socket,json,difflib,collections
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');P=Path('/root/autodl-tmp/autobot_prep_v1')
a=(P/'item1/env48329/pip_freeze.txt').read_text().splitlines();b=(N/'A1/pip_freeze_actual.txt').read_text().splitlines()
r=dict(expected_lines=len(a),actual_lines=len(b),removed=list((collections.Counter(a)-collections.Counter(b)).elements()),added=list((collections.Counter(b)-collections.Counter(a)).elements()),same_multiset=collections.Counter(a)==collections.Counter(b))
(N/'A1/pip_difference.json').write_text(json.dumps(r,indent=1));(N/'A1/pip_difference.diff').write_text('\n'.join(difflib.unified_diff(a,b,fromfile='frozen',tofile='actual'))+'\n')
print(json.dumps(r))
