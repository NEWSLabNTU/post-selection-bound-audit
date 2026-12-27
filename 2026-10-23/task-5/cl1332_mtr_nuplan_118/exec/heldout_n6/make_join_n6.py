"""Trial of the label join with one more item: join r2 plus supplement_n6.py.  Not the third revision; that one follows the signed scope page and holds every added item.
usage: python -B make_join_n6.py OUT_DIR"""
import difflib
import hashlib
import shutil
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
SRC, OUT = HERE.parent / 'heldout_chain/join_r2/code', Path(sys.argv[1])
sha = lambda b: hashlib.sha256(b).hexdigest()
raw = (SRC / 'SHA256SUMS').read_bytes()
table = dict(reversed(x.split('  ', 1)) for x in raw.decode().splitlines())
shutil.copytree(SRC, OUT / 'code', ignore=shutil.ignore_patterns('__pycache__'))
for k, v in table.items():
    assert sha((OUT / 'code' / k).read_bytes()) == v, k
old = s = (SRC / 'join_mtr.py').read_bytes().decode('utf-8')
for a, b in (
        ("    actions = meta['actions']\n    need(actions[0]['kind'] == 'S0'", "    _JOB['top1']['formal'][s].put(e, Y)\n    actions = meta['actions']\n    need(actions[0]['kind'] == 'S0'"),
        ("    _JOB['certificates'][s].read_predictions(meta)\n", "    _JOB['top1']['certificate'][s].put(e, top1(_JOB['certificates'][s].read_predictions(meta)))\n"),
        ("    rows = {}\n    for s in SYSTEMS:\n        rows[s] = fork_map(prelabel_window",
         "    import stat_inference as SI\n    import supplement_n6 as SN\n    packings = ('formal', 'certificate') if certificates else ('formal',)\n"
         "    _JOB['top1'] = {p: {s: SN.Top1Store([len(w['actions']) for w in formal[s].windows], FRAMES) for s in SYSTEMS} for p in packings}\n"
         "    rows = {}\n    for s in SYSTEMS:\n        rows[s] = fork_map(prelabel_window"),
        ("    priv.event('scores_sealed')\n    _JOB.clear()\n",
         "    priv.event('scores_sealed')\n    try:                                            # nothing here can touch what is sealed above, and a failure is only recorded\n"
         "        extra = SN.run(_JOB, ade, rows, packings, workers, priv.arrays, priv.event, SI)\n        priv.write('SUPPLEMENT_N6.json', dict(extra, scores_sha256=state['scores']))\n"
         "    except Exception as exc:                                                                              # noqa: BLE001\n        priv.event('supplement_n6_missing', packing='all', reason=type(exc).__name__)\n"
         "    priv.event('supplements_done')\n    _JOB.clear()\n")):
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
compile(s, 'join_mtr.py', 'exec')
(OUT / 'code/join_mtr.py').write_bytes(s.encode('utf-8'))
(OUT / 'code/supplement_n6.py').write_bytes((HERE / 'supplement_n6.py').read_bytes())
table['join_mtr.py'], table['supplement_n6.py'] = sha(s.encode('utf-8')), sha((HERE / 'supplement_n6.py').read_bytes())
sums = ''.join('%s  %s\n' % (table[k], k) for k in [x.split('  ', 1)[1] for x in raw.decode().splitlines()] + ['supplement_n6.py']).encode()
(OUT / 'code/SHA256SUMS').write_bytes(sums)
(OUT / 'DIFF_vs_r2.diff').write_bytes(''.join(difflib.unified_diff(old.splitlines(True), s.splitlines(True), 'r2/join_mtr.py', 'n6_trial/join_mtr.py', n=2)).encode('utf-8'))
print('JOIN_N6', sha(s.encode('utf-8')), 'SHA256SUMS', sha(sums))
