"""After the third review (release). Usage: edit12.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
Q = Path(sys.argv[1])
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b, *n in pairs:
        assert t.count(a) == (n[0] if n else 1), (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)

edit('code/release41.py',
 ("ATTACHED = {}                                                            # kind of a real label source -> True. None is attached.\n",
  "ATTACHED = {}                                    # kind of a real label source -> check(entry, seeds) of its form. None is attached.\n"),
 ("tables behind the digests (ledger41 checks them) and whether every shard is there; owner and rights of files other than the release;\n",
  "tables behind the digests (ledger41 checks them) and whether every shard is there; that a ledger's 'receipt' or 'closed' is the digest of\n"
  "its acceptance and not another one: no step compares them with anything, so whoever writes the release compares them by hand; owner and\n"
  "rights of files other than the release;\n"),
 ("'20261008': {'exception': '08B', 'original_exit': 1}}", "'20261008': {'exception': '08B', 'original_exit': 1, 'original_failure_mark': True}}"),
 ("    need(not real or d['labels']['kind'] in ATTACHED, 'label_source_not_attached')\n",
  "    if real:                                                             # before any seed is read, for all three\n"
  "        need(d['labels']['kind'] in ATTACHED, 'label_source_not_attached')\n        ATTACHED[d['labels']['kind']](d['labels'], SEEDS)\n"),
 ("    need(exe.is_file(), 'file_absent')  ", "    for p in [root.parent] + ([spare] if spare else []):\n        private(p)                                                       # as the start will ask\n"
  "    need(exe.is_file(), 'file_absent')  "),
 ("from store41 import POSIX, digest, need, read_json, sha, wire\n", "from store41 import POSIX, digest, need, private, read_json, sha, wire\n"))

edit('code/labels41.py',
 ("The caller writes the access record before scan(). Whoever attaches a real source adds a class here, its name in\nrelease41.ATTACHED, and nothing else.\"\"\"\n",
  "The caller writes the access record before scan(). Whoever attaches a real source adds a class here and, in release41.ATTACHED, its name\n"
  "with a function that checks the form of the release's entry for all three seeds; and nothing else.\"\"\"\n"))

edit('code/common41.py',
 ("def line(path):\n",
  "def stage(src, doc, seed, table, draws, truth, sink, tolerance):\n"
  "    \"\"\"The whole stage of a seed: as it is read, and as prelabel41 rehearses it. truth() -> (y, selected), asked at the first window of F.\"\"\"\n"
  "    import staged_r10 as staged\n    pair, held = paired(src, doc, seed), []\n\n"
  "    def stream():\n        held[:] = truth()\n        yield from formal(src, seed, pair, *held)\n\n"
  "    def second():\n        yield from second_view(src, seed, held[0])\n"
  "    view = NS(seed=seed, model='MTR', cuts=src.cuts, table=table, tolerance=tolerance, stream=stream(), independent=second())\n"
  "    cert = NS(seed=seed, ordered=src.ids, stream=certificate(src, seed, pair))\n"
  "    return staged.seed_stage(seed, src.ids, src.origin, view, draws, cert, pair.orders(), sink, binding(src, doc, seed))\n\n\ndef line(path):\n"),
 ("def free_gb(path):\n", "def tolerance(doc):\n    return tuple(float(x) for x in doc['science']['tolerance'])\n\n\ndef free_gb(path):\n"))

edit('code/seed41.py',
 ("        src, seed, doc, truth = self.src, self.seed, self.r.doc, self.truth\n        sink, where = self.folder('stage')\n        pair = c.paired(src, doc, seed)\n\n"
  "        def stream():\n            y = truth.take()\n            yield from c.formal(src, seed, pair, y, truth.selected)\n\n"
  "        def second():\n            yield from c.second_view(src, seed, truth.y)\n"
  "        view = NS(seed=seed, model='MTR', cuts=src.cuts, table=self.table, tolerance=tuple(float(x) for x in doc['science']['tolerance']),\n"
  "                  stream=stream(), independent=second())\n        cert = NS(seed=seed, ordered=src.ids, stream=c.certificate(src, seed, pair))\n"
  "        self.folders = [where]\n        return staged.seed_stage(seed, src.ids, src.origin, view, self.draws, cert, pair.orders(), sink, self.binding)\n",
  "        sink, where = self.folder('stage')\n        self.folders = [where]\n"
  "        return c.stage(self.src, self.r.doc, self.seed, self.table, self.draws, lambda: (self.truth.take(), self.truth.selected), sink, c.tolerance(self.r.doc))\n"),
 ("        self.binding = c.binding(src, doc, seed)\n", ""),
 ("import time\nfrom types import SimpleNamespace as NS\n", "import time\n"))

edit('code/prelabel41.py',
 ("the later steps are loaded once. It writes PRELABEL_<seed>.json: counts and digests, no forecast value. The label source is asked\n"
  "whether its files are there; nothing of them is opened.\n",
  "the later steps are loaded once. Then the whole stage of the read runs on these ledgers with a truth made from the forecasts, a point on\n"
  "the way from the winner of S0 to another path it kept, and with a tenth of the tolerance: what would refuse only once the labels are open,\n"
  "above all two fits further apart than allowed, refuses here. Its records are counted and hashed and kept nowhere.\n"
  "It writes PRELABEL_<seed>.json: counts and digests, no forecast value and no result of the stand-in. The label source is asked whether its\n"
  "files are there; nothing of them is opened.\n"),
 ("import time\n\nimport numpy as np\n", "import time\nfrom types import SimpleNamespace as NS\n\nimport numpy as np\n"),
 ("import projection39\n", "import projection39\nimport staged_r10 as staged\n"),
 ("from store41 import need, put, wire\n", "from store41 import need, put, sha, wire\n"),
 ("def run(rel, seed):\n    t0, r, doc = time.time(), c.Run(rel), rel.doc\n    tol = [float(x) for x in doc['science']['tolerance']]\n",
  "class Nowhere:\n    \"\"\"What staged_r10 writes to, without a place: nothing made with the stand-in truth can be mistaken for a reading.\"\"\"\n\n"
  "    def begin_exclusive(self, seed, arm):\n        return NS(write=len, seal_and_verify=lambda token: token, abandon=lambda: None)\n\n"
  "    def failed(self, *what):\n        pass                                             # named in the state that seed_stage returns\n\n\n"
  "def stand_in(m, raw):\n    \"\"\"(y, selected) of one window, from the forecasts and the names of the objects alone.\"\"\"\n"
  "    top = int(raw['top1'][0])\n    other = [int(k) for k in raw['kept_ids'][0] if k != top][-1]\n    a, b = (np.array(raw['traj'][0, k], np.float64) for k in (top, other))\n"
  "    return a + .7 * (b - a), frozenset(k for k in (*m.slots[1:], *m.outs) if k is not None and sha(k.encode())[0] in '02468ace')\n\n\n"
  "def run(rel, seed):\n    t0, r, doc = time.time(), c.Run(rel), rel.doc\n    tol = c.tolerance(doc)\n"),
 ("    cuts, values = ledger41.table(src.files, doc['tables'][str(seed)], seed)\n", "    cuts, values = table = ledger41.table(src.files, doc['tables'][str(seed)], seed)\n"),
 ("    pair, worst, unequal, speeds = c.paired(src, doc, seed), 0., 0, 0\n", "    pair, worst, unequal, made = c.paired(src, doc, seed), 0., 0, []\n"),
 ("            unequal += speed != common[4]\n", "            unequal += speed != common[4]\n            made.append(stand_in(m, raw))\n"),
 ("    out = dict(seed=seed, release=rel.sha,",
  "    z = c.stage(src, doc, seed, table, draws, lambda: zip(*made), Nowhere(), (tol[0] / 10, tol[1]))\n"
  "    need(z.failure is None and not staged.unfinished(z), 'stage_on_the_stand_in')\n"
  "    out = dict(seed=seed, release=rel.sha,"),
 ("context_difference_within_tolerance=True,", "context_difference_within_tolerance=True, stage_on_the_stand_in='through', stand_in_reached_C='C' in z.receipts,"))

edit('code/parent41.py',
 ("    if not r.root.exists():\n        k = 1\n",
  "    mark = r.root.with_name(r.root.name + '.USED')       # stays when the root is moved: this release makes its root once\n"
  "    if not r.root.exists():\n        need(not os.path.lexists(mark), 'root_was_made_before')\n        k = 1\n"),
 ("    if r.spare and not r.spare.exists():\n", "    if not os.path.lexists(mark):\n        put(mark, data)\n    if r.spare and not r.spare.exists():\n"))

edit('code/joint41.py',
 ("acceptance=p.returncode,\n", "acceptance=p.returncode,\n                                              disclosures=rel.doc['disclosures'], order_control=rel.doc['order_control'],\n"))
print('ok')
