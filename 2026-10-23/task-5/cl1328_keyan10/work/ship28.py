import sys
from stage28 import *
links.update(ORIGIN28=U/'wayformer/order_origin.py',PACK28=U/'FILES.json',ALT28=L/'cost28b.py')
manifest=json.loads(t(links['PACK28']))
for k in ['ORD','FF','ORIGIN28']:
 assert manifest[links[k].relative_to(U).as_posix()]==h(links[k])
final28.body+="""

## 核对所用版本 {PACK28 C2 PART}

SUPERSEDED-OK order.py 是实际摆放计算，order_origin.py 仅列来源身份。原清单同时绑定两件。{ORD ORIGIN28 PACK28}

SUPERSEDED-OK F.json 是 F 配置，FILES.json 是包含它的文件清单。{FF PACK28}

SUPERSEDED-OK cost28.py 提供基础成本计算，cost28b.py 和本轮合计脚本均导入前者。{C1 ALT28 C2 C3}

SUPERSEDED-OK partial28.txt 只保留首次命名错误的历史证据，计时采用 partial28_r2.txt。{ERR PART}
"""
sys.argv=['report28.py','SUMMARY_CL1328_r2']
import report28
