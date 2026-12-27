"""Research 11, CL1329. Build the candidate bytes that bind the signed executed-window
field, from the pinned originals, by exact single replacements. PC only, static.
Usage: python -B make_candidates.py <T5 root> <output folder>
Each output is written once (exclusive create). Prints names, sizes and SHA-256.
"""
import difflib, hashlib, sys
from pathlib import Path

T1_MAIN = ('cl1321_keyan10/candidate/t1/main.py',
           'bf2364f88651971146469d482c16f7f8fc3d7d2ce5380f529a39712c230f0893')
MT_MAIN = ('cl829_mtr_formal_training_entry/exec/cl1327_mt/main.py',
           'f05d723efd0b2a14948c38abc7befefafead5feaab3373e2dce2c1e67fc1733e')
MT_THREE = ('cl829_mtr_formal_training_entry/exec/cl1327_mt/three.py',
            '3980904011fd071c1afdbbff5d710a01f958a276ccc037749bb7e0817b1a481a')

T1_EDITS = [(
    "    import tables21\n    receive.side21=tables21.t1(products,j,1e-9)\n",
    "    import tables29\n    receive.side21=tables29.t1(products,j,1e-9)\n")]

MAIN_EDITS = [(
    "from . import native,independent,joint\n",
    "from . import native,independent,joint,executed29\n"), (
    "def summarize_one(",
    "def executed_share(z,acted,eps):\n"
    "    # CL1329. fit.acted follows the rows that produced W1, W4 and W2, so the order is shared.\n"
    "    # Separate signed scalar. Never part of native27 or of the four non-negative totals.\n"
    "    try:return executed29.seed(z.W1,z.W2,z.fit.acted['S|F0'],z.independent['W2'],acted,eps)\n"
    "    except (executed29.Mismatch,KeyError,TypeError,IndexError) as e:\n"
    "        return dict(absent=str(e) or type(e).__name__)\n"
    "def summarize_one("), (
    "        z.native27.update(windows=len(rows),empty_swap=empty,\n"
    "                          abstain_nonempty=abstain,acted=acted)\n",
    "        z.native27.update(windows=len(rows),empty_swap=empty,\n"
    "                          abstain_nonempty=abstain,acted=acted)\n"
    "        z.executed29=executed_share(z,acted,tolerances[0])\n")]

THREE_EDITS = [(
    "def collect(",
    "def attach_executed(report,products,executed):\n"
    "    # CL1329. One separate signed key beside the existing supplement, after the joint step.\n"
    "    from . import executed29\n"
    "    ok=tuple(report['passers'])\n"
    "    return executed29.attach(report['gain24'],'MTR-F',ok,executed,\n"
    "        {s:tuple(report['endpoint'][k]['per'][s][0] for k in ('W1','W2')) for s in ok},\n"
    "        {s:products[s].duals[2] for s in ok})\n"
    "\n"
    "def collect("), (
    "    products={};err={};sens={};gates={};native27={}\n",
    "    products={};err={};sens={};gates={};native27={};executed={}\n"), (
    "        if model=='MTR' and z.gate['pass']:native27[s]=z.native27\n",
    "        if model=='MTR' and z.gate['pass']:native27[s]=z.native27;executed[s]=z.executed29\n"), (
    "        report['gain24']=fitted24.after_joint(products,report,ids)\n",
    "        report['gain24']=fitted24.after_joint(products,report,ids)\n"
    "        report['gain24']=attach_executed(report,products,executed)\n")]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def build(root, rel, pin, edits):
    raw = (root / rel).read_bytes()
    assert sha(raw) == pin, rel
    text = raw.decode('utf-8')
    assert '\r' not in text, rel
    new = text
    for old, repl in edits:
        assert new.count(old) == 1, (rel, old)
        new = new.replace(old, repl)
    diff = ''.join(difflib.unified_diff(text.splitlines(True), new.splitlines(True),
                                        'pinned/' + rel, 'cl1329/' + rel, n=2))
    return new.encode('utf-8'), diff.encode('utf-8')


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'xb') as f:
        f.write(data)
    print(path.parent.name + '/' + path.name, len(data), sha(data))


def main(root, out):
    root, out = Path(root), Path(out)
    here = Path(__file__).resolve().parent
    a, da = build(root, *T1_MAIN, T1_EDITS)
    put(out / 't1' / 'main.py', a)
    put(out / 't1' / 'call29.diff', da)
    b, db = build(root, *MT_MAIN, MAIN_EDITS)
    c, dc = build(root, *MT_THREE, THREE_EDITS)
    put(out / 'mtr' / 'main.py', b)
    put(out / 'mtr' / 'three.py', c)
    put(out / 'mtr' / 'executed29.py', (here / 'executed29.py').read_bytes())
    put(out / 'mtr' / 'mtr29.diff', db + dc)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
