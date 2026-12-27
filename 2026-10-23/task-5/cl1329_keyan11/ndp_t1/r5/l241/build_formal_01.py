"""Build the formal session and the two 241 scripts of the NDPNet T1 first read (research 11, 2026-12-24, PC only;
owner approval and coordinator start conditions ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md item 6).
usage: python -I -B build_formal_01.py
Reads the gated release RELEASE_NDP_T1_FINAL03_20261224.md (2714a411...), the S5 projection receipt (25ddde0a...),
the clearance record (440c056d...) and the three lock files; takes every external value of the session from the
release's own table and checks each against the digest of the file it names.  Writes, new files only:
  formal_a01/session.json   the formal session (json, sorted keys, one line)
  formal_dry_01.sh          formal_dry.template.sh with the release, receipt and session embedded (base64)
  formal_start_01.sh        formal_start.template.sh with the three digests
Prints digests and sizes only, never a byte of the receipt."""
import base64, hashlib, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
K11 = HERE.parents[2]
T5 = K11.parent
sys.path.insert(0, str(K11 / 'ndp_s5_port' / 'l241'))
import build241

sha = lambda b: hashlib.sha256(b).hexdigest()
REL_SHA = '2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0'
PRJ_SHA = '25ddde0ac7de052a4a004077337cd9fbbb50a3da6b76d7016185798fc2f86471'
CLR_SHA = '440c056d9ba155eab8ed8e4a4e55ec84c9fd8b535593561846a7b37df51bb915'
INV = 'aad37f41e1d141f8017f0a7a96cea5fcfbfc17d3026cd053ba05ab384fa3f880'
P01 = '4ec1182aa3009f6aee162391c804f0f5c7c59d11e0f0212b30ba04160c21a952'
KIT = 'ad788ba155265eb8c74ba2f0284a59800352fbb469db9f550aaabdaa18576af6'
A = 'NDPNet-CL1330-T1-a01'
END_NS = 1798171200 * 10 ** 9            # 2026-12-25 12:00:00 +0800, the release's end_ns cell

rel = (K11 / 'ndp_t1_prelaunch' / 'RELEASE_NDP_T1_FINAL03_20261224.md').read_bytes()
prj = (K11 / 'ndp_s5_port' / 'l241' / 'restricted_pc' / 'S5_PROJECTION.json').read_bytes()
clr = (K11 / 'CLEARANCE_OWNER_NDP_T1_FIRST_READ_20261224.md').read_bytes()
assert sha(rel) == REL_SHA and sha(prj) == PRJ_SHA and sha(clr) == CLR_SHA
assert sha((K11 / 'ndp_t1' / 'r5' / 'kit05' / 't1' / 'FILES.json').read_bytes()) == KIT
assert sha((K11 / 'ndp_s5_port' / 'nl04' / 'code' / 'FILES.json').read_bytes()) == P01
text = rel.decode('utf-8')


def cell(name):
    m = re.findall(r'^\| ' + re.escape(name) + r' \| `([0-9a-f]{64})`', text, re.M)
    assert len(m) == 1, name
    return m[0]


LOCK = T5 / 'cl_mainline_ndp_lock_20261224'
external = dict(
    source=cell('source'), fixed_decision_sha256=cell('fixed_decision_sha256'),
    inventory_review_sha256=cell('inventory_review_sha256'), positive_control=cell('positive_control'),
    clearance=cell('clearance'))
projection = dict(closed=cell('projection.closed'), restricted=cell('projection.restricted'))
assert external['source'] == sha((LOCK / 'SOURCE_NDP_T1_20261224.md').read_bytes())
assert external['fixed_decision_sha256'] == sha((LOCK / 'FIXED_DECISION_NDP_T1_20261224.md').read_bytes())
assert external['inventory_review_sha256'] == sha((LOCK / 'INVENTORY_REVIEW_NDP_T1_20261224.md').read_bytes())
assert external['positive_control'] == PRJ_SHA and external['clearance'] == CLR_SHA
rec = (K11 / 'ndp_s5_port' / 'l241' / 'run_receipt_p01_01_run01.txt').read_text(encoding='utf-8').split('\n')[0]
assert ('closed %s restricted %s' % (projection['closed'], projection['restricted'])) in rec
p = json.loads(prj)
assert p['closed'] == projection['closed'] and p['restricted'] == projection['restricted']
assert re.search(r'\| 最晚起跑时间（会话 end_ns） \| %d，' % END_NS, text)
assert INV in text and ('| numeric_inventory_sha256 | aad37f41…' in text)
session = {
    'absent': [], 'attempt': A, 'cpus': [8, 11, 15, 16, 17, 18, 21, 22], 'end_ns': END_NS, 'external': external,
    'fake': [], 'kit_sha256': KIT, 'mode': 'formal', 'numeric_inventory_sha256': INV, 'package_sha256': P01,
    'policy_steps': None, 'policy_threads': 8, 'projection': projection, 'release_sha256': REL_SHA,
    'root': '/home/thsxw/cl1330_ndp_t1_' + A, 'timing_steps': 0, 'worker_bytes': 34359738368}
ses = (json.dumps(session, sort_keys=True) + '\n').encode('utf-8')
SES_SHA = sha(ses)
(HERE / 'formal_a01').mkdir(exist_ok=True)
with open(HERE / 'formal_a01' / 'session.json', 'xb') as f:
    f.write(ses)


def tpl(name, keys):
    t = (HERE / name).read_bytes().decode('utf-8')
    assert '\r' not in t, name
    for k in keys:
        assert t.count(k) == 1, (name, k)
    return t


dry = tpl('formal_dry.template.sh', ('__REL_SHA__', '__PRJ_SHA__', '__SES_SHA__', '__B64_REL__', '__B64_PRJ__', '__B64_SES__'))
dry = (dry.replace('__REL_SHA__', REL_SHA).replace('__PRJ_SHA__', PRJ_SHA).replace('__SES_SHA__', SES_SHA)
       .replace('__B64_REL__', base64.b64encode(rel).decode('ascii'))
       .replace('__B64_PRJ__', base64.b64encode(prj).decode('ascii'))
       .replace('__B64_SES__', base64.b64encode(ses).decode('ascii')))
start = tpl('formal_start.template.sh', ('__REL_SHA__', '__PRJ_SHA__', '__SES_SHA__'))
start = start.replace('__REL_SHA__', REL_SHA).replace('__PRJ_SHA__', PRJ_SHA).replace('__SES_SHA__', SES_SHA)
for name, t in (('formal_dry_01.sh', dry), ('formal_start_01.sh', start)):
    assert '__' not in t.replace('${', '') or name == 'formal_dry_01.sh'
    assert 'kill' not in t
    build241.scan(t)
    with open(HERE / name, 'xb') as f:
        f.write(t.encode('utf-8'))
    b = (HERE / name).read_bytes()
    print('RENDERED', name, sha(b), len(b))
print('SESSION formal_a01/session.json', SES_SHA, len(ses))
print('EXTERNAL', {k: v[:8] for k, v in sorted(external.items())}, 'PROJECTION', {k: v[:8] for k, v in projection.items()})
