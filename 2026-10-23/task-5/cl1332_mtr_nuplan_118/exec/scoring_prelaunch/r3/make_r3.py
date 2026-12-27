"""Third scoring bundle of one seed: the bound bundle, plus the object-order gate of b10_candidate, plus one descriptive number per action (3 s endpoint error), plus the rehearsal cases for the order disposition.
usage: python -B make_r3.py 06|07 OUT_DIR"""
import difflib
import hashlib
import json
import shutil
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
SEED, OUT = sys.argv[1], Path(sys.argv[2])
SRC = H.parent / 'b10_candidate' / ('bundle_s%s' % SEED) / 'candidate_01'
BOUND = H.parent / ('bundle_s%s_bound' % SEED) / 'candidate_01'
sha = lambda b: hashlib.sha256(b).hexdigest()
START = "    for action, input_sha, loss, query in zip(meta['actions'], meta['input_sha256'], losses, per_query):\n"
EDIT = {
    'wfledger/scoring.py': [
        ("T6_TOL_MM = 1e-6\n", "T6_TOL_MM = 1e-6\nDESCRIPTIVE = {'top1_endpoint_3s_mm': '描述用：首选轨迹第 30 帧（3.0 秒）的误差。不是登记指标，不算收益，不算舍入半径，不进任何判定'}\n"),
        ("def window_best(actions, gains):\n",
         "def descriptive_row(trajectory, gt, top1):\n"
         "    \"\"\"描述用。The last of the 30 distances that make up the Top-1 ADE, in mm, computed by the same call.\"\"\"\n"
         "    last = np.linalg.norm(np.asarray(trajectory[int(top1), :FRAMES, :2], dtype=np.float64) - gt, axis=1)[FRAMES - 1]\n"
         "    return dict(top1_endpoint_3s_mm=1000.0 * float(last))\n\n\n"
         "def window_best(actions, gains):\n"),
        ("    result = []\n" + START, "    result = []\n" + START.replace("loss, query in zip(", "loss, query, t in zip(").replace("per_query):", "per_query, trajectory):")),
        ("        if action['kind'] == 'R' and loss['top1'] != base_mode:\n", "        row['descriptive'] = descriptive_row(t, gt, loss['top1'])\n        if action['kind'] == 'R' and loss['top1'] != base_mode:\n"),
    ],
    'registered_scores.py': [
        (START, START.replace("loss, query in zip(", "loss, query, t in zip(").replace("per_query):", "per_query, trajectory):")),
        ("        if action['kind'] == 'R' and loss['top1'] != base_mode:\n", "        row['descriptive'] = registered.descriptive_row(t, gt, loss['top1'])\n        if action['kind'] == 'R' and loss['top1'] != base_mode:\n"),
        ("        receipt = dict(status='passed', ledger_sha256=ledger.sha256,\n", "        receipt = dict(status='passed', descriptive_fields=registered.DESCRIPTIVE, ledger_sha256=ledger.sha256,\n"),
    ],
    'oracle_mtr.py': [
        ("    facts = dict(windows=len(rows), actions=0, checked=0,", "    facts = dict(windows=len(rows), actions=0, checked=0, endpoint_checked=0, max_endpoint_error_mm=0.0,"),
        ("            switched = kind[j] == 2 and top[j] != top[0]\n", "            assert set(g['descriptive']) == {'top1_endpoint_3s_mm'} and 'descriptive' not in rad and 'top1_endpoint_3s_mm' not in g['gains']\n            switched = kind[j] == 2 and top[j] != top[0]\n"),
        ("            facts['checked'] += 1\n", "            facts['checked'] += 1\n"
         "            lo, hi = true_ade(t[j][top[j]][29:30], label[29:30])                              # one frame: the 3.0 s endpoint of the scored trajectory\n"
         "            stored = Fraction.from_float(g['descriptive']['top1_endpoint_3s_mm'])\n"
         "            off = max(lo - stored, stored - hi, Fraction(0))\n"
         "            assert off <= hi * Fraction(1, 2 ** 50) + Fraction(1, 2 ** 40), (wid, j, 'endpoint')\n"
         "            facts['endpoint_checked'] += 1\n"
         "            facts['max_endpoint_error_mm'] = max(facts['max_endpoint_error_mm'], float(off))\n"),
    ],
}


def edit(name, text, pairs):
    for a, b in pairs:
        if text.count(a) != 1:
            sys.exit('replacement count %d in %s: %r' % (text.count(a), name, a[:90]))
        text = text.replace(a, b)
    return text


def main():
    old = json.loads((SRC / 'candidate_manifest.json').read_text(encoding='utf-8'))
    for k, v in old.items():
        assert sha((SRC / k).read_bytes()) == v, k
    dst = OUT / 'candidate_01'
    shutil.copytree(SRC, dst, ignore=shutil.ignore_patterns('__pycache__'))
    for name, pairs in EDIT.items():
        raw = (SRC / name).read_bytes()
        assert b'\r' not in raw, name
        new = edit(name, raw.decode('utf-8'), pairs).encode('utf-8')
        compile(new, name, 'exec')
        (dst / name).write_bytes(new)
    extra = {'rehearse_mtr.py'}
    (dst / 'rehearse_mtr.py').write_bytes((H / 'rehearse_mtr.py').read_bytes())
    compile((dst / 'rehearse_mtr.py').read_bytes(), 'rehearse_mtr.py', 'exec')
    new = {str(p.relative_to(dst)).replace('\\', '/'): sha(p.read_bytes()) for p in sorted(dst.rglob('*')) if p.is_file() and p.name != 'candidate_manifest.json'}
    changed = {k for k in new if new[k] != old.get(k)}
    assert changed == set(EDIT) | extra and set(new) == set(old), changed
    (dst / 'candidate_manifest.json').write_bytes(json.dumps(new, sort_keys=True).encode())
    diff = ''
    for k in sorted(new):
        a = (BOUND / k).read_bytes().decode('utf-8').splitlines(True) if (BOUND / k).exists() else []
        b = (dst / k).read_bytes().decode('utf-8').splitlines(True)
        diff += ''.join(difflib.unified_diff(a, b, 'bound/' + k if a else '/dev/null', 'r3/' + k, n=2))
    (OUT / 'DIFF_vs_bound.diff').write_bytes(diff.encode('utf-8'))
    print('R3', SEED, 'files', len(new), 'changed against the bound bundle', sorted(k for k in new if not (BOUND / k).exists() or sha((BOUND / k).read_bytes()) != new[k]))
    print('manifest', sha((dst / 'candidate_manifest.json').read_bytes()), 'diff', sha(diff.encode('utf-8')))


if __name__ == '__main__':
    main()
