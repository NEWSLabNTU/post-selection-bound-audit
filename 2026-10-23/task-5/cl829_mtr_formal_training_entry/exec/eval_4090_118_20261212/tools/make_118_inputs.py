"""Build the small 118 inputs from the saved records (bytes checked by digest).  usage: python -B make_118_inputs.py
payload/EVAL_FORMAL_118.json  the 118 smoke config 5d2985eb with mtr.anchors -> the 06 anchor file (c1d3ca46) at its 118 path
payload/nuplan_intention_points.pkl  the 06 anchor file from 142 (c1d3ca46)
payload/A1_EVAL_CONFIG.json  a1's resolved model config (the build must match it except for paths)
payload/WEIGHTS_06_E40.json  weights spec for formal_model_118.build
Prints one sha256 line per output.  Refuses to overwrite.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

E = Path(__file__).resolve().parent.parent
A1 = E.parent / 'label_free_throughput_20261206' / 'nuplan' / 'fetched_a1' / 'run_a1' / 'EVAL_CONFIG.json'
ROOT118 = '/home/thsxw/mtr_eval_118_20261212'
ANCH = 'c1d3ca46cde28bebfc4c41baf5f2cef699ceb242ccc4fea10bfdfd71633b38fa'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def between(name, a, b):
    raw = (E / 'records' / name).read_bytes().replace(b'\r\n', b'\n')
    s = raw.index(a) + len(a) + 1
    return raw[s:raw.index(b'\n' + b)]


cfg = between('read_118_config_01_out.txt', b'== CONFIG_JSON_BEGIN', b'== CONFIG_JSON_END')
if sha(cfg) != '5d2985eb9012be798e1a654538adf2626a210d5bef2fba4c34295f2e42d69d39':
    cfg += b'\n'
assert sha(cfg) == '5d2985eb9012be798e1a654538adf2626a210d5bef2fba4c34295f2e42d69d39', sha(cfg)
doc = json.loads(cfg)
old = doc['mtr']['anchors']
doc['mtr']['anchors'] = {'path': ROOT118 + '/payload/nuplan_intention_points.pkl', 'sha256': ANCH}
out_cfg = (json.dumps(doc, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')
anch = base64.b64decode(between('read_142_anchors_02_out.txt', b'== ANCHORS_B64_BEGIN', b'== ANCHORS_B64_END'))
assert sha(anch) == ANCH and len(anch) == 654
a1 = A1.read_bytes()
assert sha(a1) == '2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d'
spec = (json.dumps({'weights': '/home/thsxw/labdrive_home/mtr_formal/nuplan/20261006/epoch=040-bbb2dada56e554676.ckpt.replica',
                    'weights_sha256': 'd9e2072724b38cfa60d8e09f66b83d848a566330365f6f08d28764d5880338bb', 'epoch': 40,
                    'run_id': 'bb2dada56e5546769cbf5c08950e2de9', 'a1_eval_config': ROOT118 + '/payload/A1_EVAL_CONFIG.json'},
                   indent=1, sort_keys=True) + '\n').encode()
print('anchors in the smoke config', json.dumps(old))
for n, b in (('EVAL_FORMAL_118.json', out_cfg), ('nuplan_intention_points.pkl', anch), ('A1_EVAL_CONFIG.json', a1), ('WEIGHTS_06_E40.json', spec)):
    p = E / 'payload' / n
    if p.exists():
        sys.exit('exists ' + str(p))
    p.write_bytes(b)
    print('%s  payload/%s' % (sha(b), n))
