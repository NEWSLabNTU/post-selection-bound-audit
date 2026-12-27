"""Journals new against original, column by column; then a value search for any FDE of a window or an input in every record
and in every joint member: float64 at every byte offset, and every number in the JSON lines."""
import json, math, re, sys
from pathlib import Path
HERE = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
FF6 = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff6')
MINE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import made35 as d
import numpy as np


def journal(path):
    b = path.read_bytes()
    line, _, rest = b.partition(b'\n')
    h = json.loads(line); rows = []
    k, o = len(h['columns']), len(h['order_columns'])
    while rest:
        line, _, rest = rest.partition(b'\n')
        r = json.loads(line)
        s1, s2 = 8 * r['rows'] * k, 8 * r['order_rows'] * o
        rows.append((r, np.frombuffer(rest[:s1], '<f8').reshape(-1, k), np.frombuffer(rest[s1:s1 + s2], '<f8').reshape(-1, o)))
        assert len(rest) >= s1 + s2
        rest = rest[s1 + s2:]
    return h, rows


for folder, orig in (('s06', 'orig06'), ('s08', 'orig08'), ('s07_refused', 'orig07r')):
    for arm in ('F', 'C'):
        if not (FF6 / folder / arm).exists():
            print(folder, arm, 'absent in both', not (MINE / orig / arm).exists()); continue
        (h, a), (g, b) = journal(FF6 / folder / arm), journal(MINE / orig / arm)
        cut = [j for j, c in enumerate(g['columns']) if 'FDE' not in c]
        head = {k: (g[k], h[k]) for k in g if g[k] != h[k]}
        same = [x[0] == y[0] and x[1].tobytes() == y[1][:, cut].tobytes() and x[2].tobytes() == y[2].tobytes() for x, y in zip(a, b)]
        print(folder, arm, 'rows', len(a), len(b), 'every remaining column, order block and row head byte-equal', all(same) and len(a) == len(b),
              '| columns', h['columns'] == [g['columns'][j] for j in cut], '| other header changes', sorted(set(head) - {'columns'}))
        # what the columns say they are, from the generator
        worst = 0.
        for i in (0, 3, 7, 24):
            seed = int(h['seed'])
            m, raw, y, cv, o = d.window(seed, i, 6, folder != 's07_refused', 'raw')
            if arm == 'C': raw = d.certificate(seed, i, raw)
            q, p = raw['traj'].astype(float), raw['probs']
            j = 1000 * np.sqrt(((q - y) ** 2).sum(-1)).mean(-1)
            col = np.column_stack((j[np.arange(len(p)), p.argmax(1)], (j * p).sum(1), np.take_along_axis(j, raw['kept_ids'], 1).min(1)))
            worst = max(worst, np.abs(np.column_stack((col, col[0] - col)) - a[i][1]).max())
        print('   declared columns against the generator, largest difference %.1e mm' % worst)

# --------------------------------------------------------------- search
def fde_set(seed, good):
    out = []
    for i in range(d.n):
        m, raw, y, cv, o = d.window(seed, i, 6, good, 'raw')
        for r in (raw, d.certificate(seed, i, raw)):
            e = 1000 * np.linalg.norm(r['traj'][:, :, 29].astype(float) - y[29], axis=-1)     # all 64 paths of all inputs
            t = r['probs'].argmax(1)
            top = e[np.arange(len(t)), t]
            out += [e.ravel(), top, top[0] - top, 1000 * np.abs(r['traj'][0, t[0], 29].astype(float) - y[29]), y[29], y[29] * 1000]
    x = np.unique(np.abs(np.concatenate(out)))
    return x[x > 1e-3]


def hits(x, table):
    x = np.abs(np.asarray(x, dtype=float)); x = x[np.isfinite(x) & (x > 1e-3) & (x < 1e9)]
    j = np.clip(np.searchsorted(table, x), 1, len(table) - 1)
    near = np.minimum(np.abs(table[j] - x), np.abs(table[j - 1] - x))
    return x[near <= 1e-11 * np.maximum(x, 1)]


NUM = re.compile(rb'-?\d+\.\d+(?:e-?\d+)?')
for folder, seed, good in (('s06', 20261006, True), ('s07', 20261007, True), ('s08', 20261008, True), ('s07_refused', 20261007, False)):
    table = fde_set(seed, good)
    print(folder, 'values searched for', len(table))
    for f in sorted((FF6 / folder).iterdir()):
        if f.name in ('receipts.json', 'test_only.json'): continue
        b = f.read_bytes()
        found = 0
        for off in range(8):
            x = np.frombuffer(b[off:off + (len(b) - off) // 8 * 8], '<f8')
            with np.errstate(all='ignore'):
                found += len(hits(x, table))
        text = hits([float(t) for t in NUM.findall(b)], table)
        names = sorted(set(re.findall(rb'"([^"]*(?:FDE|fde|end)[^"]*)"', b)))[:12]
        print('   %-13s binary hits %d, text hits %d %s  names with FDE or end: %s' % (f.name, found, len(text), text[:3].tolist(), names))
for joint in ('jointA', 'jointB'):
    table = np.unique(np.concatenate([fde_set(s, g) for s, g in ((20261006, True), (20261007, joint == 'jointA'), (20261008, True))]))
    for f in sorted((FF6 / joint / 'aggregate').iterdir()):
        t = hits([float(t) for t in NUM.findall(f.read_bytes())], table)
        print('   ', joint, f.name, 'text hits', len(t), t[:3].tolist())
