"""join_mtr.py, second revision: the 3 s endpoint error (descriptive) per action and per frozen arm is kept in the sealed scores, so the one label opening need not be repeated for it.
usage: python -B make_join_r2.py OUT_DIR"""
import difflib
import hashlib
import shutil
import sys
from pathlib import Path
SRC = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_label_join_20261212/r1/code')
OUT = Path(sys.argv[1])
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = (SRC / 'SHA256SUMS').read_bytes()
assert sha(raw) == '8efb85b6c351071a30e6bef42ac03681d4df65b597586e81c8fee7b6db7fd7d0'
table = dict(reversed(x.split('  ', 1)) for x in raw.decode().splitlines())
shutil.copytree(SRC, OUT / 'code', ignore=shutil.ignore_patterns('__pycache__'))
for k, v in table.items():
    assert sha((OUT / 'code' / k).read_bytes()) == v, k
old = s = (SRC / 'join_mtr.py').read_bytes().decode('utf-8')
for a, b in (
        ("'native_winner_ade_mm', 'calibrated_top1_ade_mm')\n", "'native_winner_ade_mm', 'calibrated_top1_ade_mm', 'top1_endpoint_3s_mm')\n"
         "DESCRIPTIVE = {'top1_endpoint_3s_mm': '描述用：首选轨迹第 30 帧（3.0 秒）的误差。不是登记指标，不进任何统计和判定', 'arms_endpoint_3s_mm': '描述用：各冻结臂第 30 帧（3.0 秒）的误差。不进任何统计和判定'}\n"),
        ("def losses_window(task):\n", "def endpoint(trajectory, y):\n    \"\"\"描述用: the last of the 30 distances of the registered form, in mm.\"\"\"\n    return 1000.0 * float(np.linalg.norm(trajectory - y, axis=1)[FRAMES - 1])\n\n\ndef losses_window(task):\n"),
        ("        out[4, i] = ade(Y - corr, y)\n", "        out[4, i] = ade(Y - corr, y)\n        out[5, i] = endpoint(Y, y)\n"),
        ("        return out, {}\n", "        return out, {}, {}\n"),
        ("    arms = {}\n    if packing == 'formal':\n", "    arms, ends = {}, {}\n    if packing == 'formal':\n"),
        ("        arms = {name: ade(value, y) if np.isfinite(value).all() else math.nan for name, value in source.items()}\n    return out, arms\n",
         "        arms = {name: ade(value, y) if np.isfinite(value).all() else math.nan for name, value in source.items()}\n        ends = {name: endpoint(value, y) if np.isfinite(value).all() else math.nan for name, value in source.items()}\n    return out, arms, ends\n"),
        ("np.cumsum([p.shape[1] for p, _ in parts])", "np.cumsum([p.shape[1] for p, _, _ in parts])"),
        ("np.concatenate([p for p, _ in parts], axis=1)", "np.concatenate([p for p, _, _ in parts], axis=1)"),
        ("if any(x in arms for _, arms in parts)]", "if any(x in arms for _, arms, _ in parts)]"),
        ("arms = {x: np.array([p.get(x, math.nan) for _, p in parts]) for x in names}\n", "arms = {x: np.array([p.get(x, math.nan) for _, p, _ in parts]) for x in names}\n            ends = np.array([[p.get(x, math.nan) for _, _, p in parts] for x in names], dtype=np.float64).reshape(len(names), n)\n"),
        ("arms=np.array([arms[x] for x in names], dtype=np.float64).reshape(len(names), n)))\n", "arms=np.array([arms[x] for x in names], dtype=np.float64).reshape(len(names), n), arms_endpoint_3s_mm=ends))\n"),
        ("dict(schema='cl829-mtr-heldout-scores-v1', files=files,", "dict(schema='cl829-mtr-heldout-scores-v1', descriptive_fields=DESCRIPTIVE, files=files,")):
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
compile(s, 'join_mtr.py', 'exec')
(OUT / 'code/join_mtr.py').write_bytes(s.encode('utf-8'))
table['join_mtr.py'] = sha(s.encode('utf-8'))
sums = ''.join('%s  %s\n' % (table[k], k) for k in (x.split('  ', 1)[1] for x in raw.decode().splitlines())).encode()
(OUT / 'code/SHA256SUMS').write_bytes(sums)
(OUT / 'DIFF_vs_r1.diff').write_bytes(''.join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), 'r1/join_mtr.py', 'r2/join_mtr.py', n=2)).encode('utf-8'))
print('JOIN_R2', sha(s.encode('utf-8')), 'SHA256SUMS', sha(sums))
