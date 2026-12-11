"""CL436 supplement 12, T2 and T3 on dev33: the formal-scale and small cohorts of supplement 11 with dev33 as the bound
package. Generates nothing: the cohort files are only named. Judges only that no path of dev32 is left.

  python -B m_config33.py NAME     reads S11_T32_COHORTS/NAME/config.json; writes S11_T/cohorts/NAME/config.json (new)
"""
import json
import os
import sys

import tlib as L
from standin.dev_spine import bound_cfg

D, T, SRC, D32 = (os.environ[k] for k in ('S11_D', 'S11_T', 'S12_T11', 'S12_D32'))
name = sys.argv[1]
src = os.path.join(SRC, 'cohorts', name, 'config.json')
cfg = L.jload(src)
cfg.update(bound_cfg(D))
text = json.dumps(cfg, indent=1, ensure_ascii=False)
if D32 + '/' in text:
    print('FAIL a path of dev32 is left in the configuration')
    sys.exit(1)
dst = os.path.join(T, 'cohorts', name)
os.makedirs(dst)
with open(os.path.join(dst, 'config.json'), 'x', encoding='utf-8') as f:
    f.write(text)
layout = os.path.join(T, 'layout.json')
if not os.path.exists(layout):
    with open(os.path.join(SRC, 'layout.json'), 'rb') as a, open(layout, 'xb') as b:
        b.write(a.read())
print(json.dumps({'cohort': name, 'source_config_sha256': L.sha_file(src),
                  'config_sha256': L.sha_file(os.path.join(dst, 'config.json')),
                  'layout_sha256': L.sha_file(layout)}))
