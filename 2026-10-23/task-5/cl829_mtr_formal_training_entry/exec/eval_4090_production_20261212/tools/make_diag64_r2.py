"""Second version of the unrun double-precision test: the two custom attention operators exist only in single precision, so the double
model needs torch replacements, and a fifth criterion shows that the double model computes the same function.  Refuses to overwrite."""
import hashlib
from pathlib import Path
H = Path(__file__).resolve().parent.parent


def put(p, t):
    if p.exists():
        raise SystemExit('exists %s' % p)
    p.write_bytes(t.encode('utf-8'))
    print(hashlib.sha256(p.read_bytes()).hexdigest(), p.relative_to(H).as_posix())


def edit(name, out, pairs):
    t = (H / name).read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:70])
        t = t.replace(a, b)
    put(H / out, t)


edit('PLAN_DIAG_FLOAT64.md', 'PLAN_DIAG_FLOAT64_r2.md', [
    ('# K5、K6a、K6b 超线的判别实验：双精度重跑（写在运行之前）\n', '# K5、K6a、K6b 超线的判别实验：双精度重跑 r2（写在运行之前）\n'),
    ('Tier 0 - 错了只失去一轮诊断；恢复途径：改脚本重跑。\n', 'Tier 0 - 错了只失去一轮诊断；恢复途径：改脚本重跑。\n\n取代 PLAN_DIAG_FLOAT64.md（92a7702d，没有运行过）：两个自定义注意力算子也只有单精度版，双精度副本改用同一算式的 PyTorch 写法，因此加 F5。\n'),
    ('| F4 | 双精度下没有一个动作的折线选择在两种打包之间不同 | 同上 |\n', '| F4 | 双精度下没有一个动作的折线选择在两种打包之间不同 | 同上 |\n| F5 | 同一打包下，单精度与双精度输出之差的中位数不超过 0.1 mm | 双精度副本算的不是同一个函数，结果作废 |\n'),
    ('四条全过的组', '五条全过的组'),
    ('自定义的最近邻算子只认单精度，它的输入是原始坐标，转换没有损失，返回的只有序号。', '自定义的最近邻算子只认单精度，它的输入是原始坐标，转换没有损失，返回的只有序号。两个注意力算子（成对点积、加权求和）在双精度副本里换成同一算式的 PyTorch 写法。')])
edit('tools/diag_float64.py', 'tools/diag_float64_r2.py', [
    ('python -B diag_float64.py JOB', 'python -B diag_float64_r2.py JOB'), ('applies PLAN_DIAG_FLOAT64.md', 'applies PLAN_DIAG_FLOAT64_r2.md'), ('judge_float64.py', 'judge_float64_r2.py'),
    ('def to_double(adapter, torch):\n', '''def gathered(key_batch_cnt, index_pair_batch, index_pair, features):
    """Key rows of every (query, slot) pair, zero where the pair is empty: (queries, slots, heads, dim)."""
    start = key_batch_cnt.long().cumsum(0) - key_batch_cnt.long()
    empty = index_pair < 0
    rows = start[index_pair_batch.long()][:, None] + index_pair.long().clamp(min=0)
    return features[rows] * (~empty)[..., None, None].to(features.dtype)


def pair_weight(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, query, key):
    return (query[:, None] * gathered(key_batch_cnt, index_pair_batch, index_pair, key)).sum(-1)


def pair_value(query_batch_cnt, key_batch_cnt, index_pair_batch, index_pair, weight, value):
    return (weight[..., None] * gathered(key_batch_cnt, index_pair_batch, index_pair, value)).sum(1)


def to_double(adapter, torch):
'''),
    ('    torch.set_default_dtype(torch.float64)\n', '''    for name in ('attention_utils', 'attention_utils_v2'):
        ops = sys.modules['unitraj.models.mtr.ops.attention.' + name]
        ops.attention_weight_computation, ops.attention_value_computation = pair_weight, pair_value
    torch.set_default_dtype(torch.float64)
''')])
edit('tools/judge_float64.py', 'tools/judge_float64_r2.py', [
    ('"""Criteria of PLAN_DIAG_FLOAT64.md on diag_float64.py\'s output.  usage: python -B judge_float64.py', '"""Criteria of PLAN_DIAG_FLOAT64_r2.md on diag_float64_r2.py\'s output.  usage: python -B judge_float64_r2.py'),
    ("            ('F4 double precision: no changed map selection', all(r['changed64'] == 0 for r in a))]\n",
     "            ('F4 double precision: no changed map selection', all(r['changed64'] == 0 for r in a)),\n"
     "            ('F5 the double model computes the same function', len(a) > 0 and all(sorted(r[k] for r in a)[len(a) // 2] <= 0.1 for k in ('A32_A64_mm', 'B32_B64_mm')))]\n"),
    ("    print('FACT double: largest", "    print('FACT distance of single from double, mm, median: %.4f %.4f' % tuple(sorted(r[k] for r in a)[len(a) // 2] for k in ('A32_A64_mm', 'B32_B64_mm')))\n    print('FACT double: largest"),
    ("            bad = {n[:2] for n, o in judge(b) if not o}\n", "            bad = {n[:2] for n, o in judge(b) if not o}\n"),
    ("        print('SELFTEST %d/4' % good)\n", "        bad = {n[:2] for n, o in judge([dict(r, A32_A64_mm=r['A32_A64_mm'] + 1) for r in a]) if not o}\n        good += 'F5' in bad and 'F5' not in was\n"
     "        print('SELFTEST F5', 'refused' if 'F5' in bad and 'F5' not in was else 'NOT SHOWN', sorted(bad))\n        print('SELFTEST %d/5' % good)\n")])
t = (H / 'remote/run_diag64.sh').read_text(encoding='utf-8')
for old, new in (('diag_float64.py', 'diag_float64_r2.py'), ('judge_float64.py', 'judge_float64_r2.py')):
    body = (H / 'tools' / old).read_text(encoding='utf-8').rstrip('\n')
    assert t.count(body) == 1
    t = t.replace(body, (H / 'tools' / new).read_text(encoding='utf-8').rstrip('\n'))
    t = t.replace(hashlib.sha256((H / 'tools' / old).read_bytes()).hexdigest(), hashlib.sha256((H / 'tools' / new).read_bytes()).hexdigest())
    for a in ("cat > %s <<", "  %s' | sha256sum", "$PY -B -u %s ", "$PY -B %s "):
        t = t.replace(a % old, a % new)
assert t.count('grep -q DIAG_ALL_END $P/diag_03/RUN_DIAG.log') == 1
t = t.replace('grep -q DIAG_ALL_END $P/diag_03/RUN_DIAG.log', 'grep -q DIAG_ALL_END $P/diag_03/RUN_DIAG.log\ngrep -q RUN_END $P/noise_r1/RUN.log')
put(H / 'remote/run_diag64_r2.sh', t)
