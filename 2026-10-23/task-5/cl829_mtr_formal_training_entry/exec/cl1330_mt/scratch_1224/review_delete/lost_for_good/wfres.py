import json, sys, common_lost as K
from pathlib import Path
for n in sys.argv[1:]:
    d = json.loads((Path(K.R) / 'from_c_1224/session/workflows' / n).read_text('utf-8'))
    print('#####', n); print(json.dumps(d.get('result'), ensure_ascii=False, indent=0)[:7000])
