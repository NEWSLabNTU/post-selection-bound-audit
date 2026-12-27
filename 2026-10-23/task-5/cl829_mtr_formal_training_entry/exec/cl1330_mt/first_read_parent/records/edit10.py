"""After the first review (one-shot right and recovery). Usage: edit10.py <folder with code/ and rehearsal/>"""
import os, sys
from pathlib import Path
Q = Path(sys.argv[1])
def edit(name, *pairs):
    p = Q / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    q = p.with_suffix('.new')
    q.write_text(t, 'utf-8', newline='\n')
    os.replace(q, p)

edit('code/release41.py',
 ("  - host, user, interpreter with its versions, time, attempt, seeds, counts, code folder: those of the running process and of this read\n",
  "  - host, user, interpreter with its versions, attempt, seeds, counts, code folder: those of the running process and of this read\n"
  "  - now lies in the period of validity, until the first label of the run is opened. A run that has begun is carried to its end: the\n"
  "    release was valid when it began, and a new one could only read the first seed again\n"),
 ("    if now_ns is not None:\n        need(type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')\n", ""),
 ("def check(path, expected, *, now_ns, code_root, host, uid, interpreter):\n"
  "    \"\"\"now_ns None: the caller has no label ahead of it, the period of validity is not asked. host, uid (0 on Windows) and interpreter\n"
  "    (its path) are those of the running process; the versions are read here.\"\"\"\n",
  "def check(path, expected, *, now_ns, code_root, host, uid, interpreter):\n"
  "    \"\"\"host, uid (0 on Windows) and interpreter (its path) are those of the running process; the versions are read here.\"\"\"\n"),
 ("        need(hashed(root / 'admin' / 'RELEASE.json') == expected, 'root_in_use')\n",
  "        need(hashed(root / 'admin' / 'RELEASE.json') == expected, 'root_in_use')\n"
  "    begun = os.path.lexists(root / 'admin' / ('ACCESS_%d.jsonl' % SEEDS[0]))  # under a root that is this release's own\n"
  "    need(begun or type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')\n"))

edit('code/common41.py',
 ("def release(path, expected, labels_ahead=True):\n    \"\"\"labels_ahead False: a step after the last label is not stopped by the end of the validity.\"\"\"\n"
  "    return release41.check(Path(path), expected, now_ns=time.time_ns() if labels_ahead else None, code_root=HERE,\n",
  "def release(path, expected):\n    return release41.check(Path(path), expected, now_ns=time.time_ns(), code_root=HERE,\n"),
 ("def line(path):\n",
  "def lock(path, word):\n    \"\"\"Held as long as the returned file is open; no child inherits it.\"\"\"\n"
  "    f = open(path, 'a+b')\n    try:\n        if POSIX:\n            import fcntl\n            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)\n"
  "        else:\n            import msvcrt\n            f.seek(0)\n            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)\n"
  "    except OSError:\n        f.close()\n        raise Refused(word) from None\n    return f\n\n\ndef line(path):\n"))

edit('code/joint41.py', ("c.release(sys.argv[1], sys.argv[2], labels_ahead=False)", "c.release(sys.argv[1], sys.argv[2])"))

edit('code/labels41.py',
 ("A source offers two things, each once, in this order:\n",
  "A source offers three things, in this order:\n  ready()           raises Refused('label_source_absent') unless all it will open is there and readable; it opens nothing of it. It is\n"
  "                    asked for every seed in the label-free pass and once more right before the access record\n"),
 ("  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; a window without an annotation is not in it\n",
  "  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; a window without an annotation is not in it\n"
  "scan() is called once, whatever happens. annotations() may be asked again only if it raised.\n"),
 ("import json\nfrom io import BytesIO\n", "import json\nimport os\nimport stat\nfrom io import BytesIO\n"),
 ("    def scan(self, rows):\n",
  "    def ready(self):\n        for x in self.entry.values():\n            try:\n                ok = stat.S_ISREG(os.lstat(x['path']).st_mode) and os.access(x['path'], os.R_OK)\n"
  "            except OSError:\n                ok = False\n            need(ok, 'label_source_absent')\n\n    def scan(self, rows):\n"),
 ("        self.once('annotations')\n        a = self.entry['annotations']\n        out = json.loads(self.files.get(a['path'], a['sha256']))\n",
  "        a = self.entry['annotations']\n        out = json.loads(self.files.get(a['path'], a['sha256']))\n        self.once('annotations')\n"))

edit('code/prelabel41.py',
 ("the later steps are loaded once. It writes PRELABEL_<seed>.json: counts and digests, no forecast value. No label source is touched.\n",
  "the later steps are loaded once. It writes PRELABEL_<seed>.json: counts and digests, no forecast value. The label source is asked\n"
  "whether its files are there; nothing of them is opened.\n"),
 ("import common41 as c\nimport ledger41\n", "import common41 as c\nimport labels41\nimport ledger41\n"),
 ("    for name in ('seed41', 'joint41', 'check_records40', 'check_extra40', 'labels41'):\n", "    for name in ('seed41', 'joint41', 'check_records40', 'check_extra40'):\n"),
 ("    src = c.reader(rel, 'prelabel_%d' % seed)\n", "    src = c.reader(rel, 'prelabel_%d' % seed)\n    labels41.attach(rel, src.files, seed).ready()\n"))

edit('code/parent41.py',
 ("          may be given again after a stop; a seed whose access exists without its hand-over is never started again\n",
  "          may be given again after a stop. A seed whose access exists without its hand-over is never read again; if its process died\n"
  "          after all its records were sealed, it is only closed: the acceptance is run on them and the hand-over is written\n"),
 ("import os\nimport subprocess\n", "import os\nimport subprocess\n"),
 ("def lock(path):\n    f = open(path, 'a+b')\n    try:\n        if POSIX:\n            import fcntl\n            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)\n"
  "        else:\n            import msvcrt\n            f.seek(0)\n            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)\n"
  "    except OSError:\n        raise Refused('another_parent_is_running')\n    return f\n\n\n", ""),
 ("    \"\"\"The folders of the run, made once and bound to this release.\"\"\"\n",
  "    \"\"\"The folders of the run, made once and bound to this release. They get their name when they are complete, so a stop here leaves\n"
  "    <root>.making_<k> and the same line works again.\"\"\"\n"),
 ("        fresh(r.root.parent, r.root.name)\n        for x in ('admin', 'orders', 'joint'):\n            fresh(r.root, x)\n        put(r.admin / 'RELEASE.json', data)\n",
  "        k = 1\n        while os.path.lexists(r.root.parent / ('%s.making_%d' % (r.root.name, k))):\n            k += 1\n"
  "        new = fresh(r.root.parent, '%s.making_%d' % (r.root.name, k))\n        for x in ('admin', 'orders', 'joint'):\n            fresh(new, x)\n"
  "        put(new / 'admin' / 'RELEASE.json', data)\n        os.rename(new, r.root)\n        sync(r.root.parent)\n"),
 ("from store41 import POSIX, Refused, fresh, need, private, put, read_json, sha, wire\n", "from store41 import POSIX, fresh, need, private, put, read_json, sha, sync, wire\n"),
 ("    p, peak, told = child['p'], None, set(r.admin.glob('HOLD_*.json'))\n", "    p, peak, told, full = child['p'], None, set(r.admin.glob('HOLD_*.json')), False\n"),
 ("        time.sleep(r.doc['poll_seconds'])\n    for f in child['files']:\n",
  "        if not full and c.free_gb(r.root) < 1:           # a step that cannot write waits silently\n            full = True\n"
  "            c.say(step=child['name'], state='less than 1 GB free at the root')\n        time.sleep(r.doc['poll_seconds'])\n    for f in child['files']:\n"),
 ("    need(not r.path('ACCESS', int(name)).exists(), 'attempt_consumed')\n    return finish(r, start(r, name, 'seed41.py', *args, name))\n",
  "    begun = r.path('ACCESS', int(name)).exists()\n    need(not begun or r.path('STATE', int(name)).exists(), 'attempt_consumed')\n"
  "    return finish(r, start(r, name, 'seed41.py', *args, name, *(('close',) if begun else ())))\n"),
 ("    rel = c.release(path, expected, labels_ahead=what != 'joint')\n", "    rel = c.release(path, expected)\n"),
 ("    with lock(r.admin / 'LOCK'):\n", "    with c.lock(r.admin / 'LOCK', 'another_parent_is_running'):\n"))

edit('code/seed41.py',
 ("there spends nothing. Then ACCESS_<seed>.jsonl is created exclusively and synced, and only then the source is opened, once. The truth\n",
  "there spends nothing. Then the label source is asked whether its files are there, ACCESS_<seed>.jsonl is created exclusively and synced,\n"
  "and only then the source is opened, once. The truth\n"),
 ("  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed\n"
  "  accept  a person has judged what the acceptance refused; the records stay as they are\n",
  "  stage   the whole stage once more in a new folder with the truth still in memory; only where the stage itself failed\n"
  "  accept  a person has judged what the acceptance refused; the records stay as they are. Not offered where it gave no verdict\n"),
 ("The label source is never opened a second time. SIGHUP, SIGINT and SIGTERM are ignored from the access on.\n"
  "HANDED_<seed>.json is written last. Exit 0 done, 10 refused with nothing spent, 20 ended by an order.\n"
  "Usage (by parent41.py): seed41.py <release> <sha256> <seed>\"\"\"\n",
  "The label source is never scanned a second time. SIGHUP, SIGINT and SIGTERM are ignored from the access on.\n"
  "STATE_<seed>.json is written when all records are sealed, HANDED_<seed>.json last. If the process dies between the two, 'close' makes\n"
  "the hand-over from the sealed records and the state: no label, no ledger and no reader is touched.\n"
  "Exit 0 done, 10 refused with nothing spent (with 'close': refused, nothing changed), 20 ended by an order.\n"
  "Usage (by parent41.py): seed41.py <release> <sha256> <seed> [close]\"\"\"\n"),
 ("class Truth:\n    \"\"\"The one opening of the label source.\"\"\"\n\n    def __init__(self, r, src, seed):\n"
  "        self.r, self.src, self.seed, self.y, self.selected, self.opened = r, src, seed, None, None, False\n\n"
  "    def take(self):\n        if self.y is None:\n            need(not self.opened, 'label_source_consumed')\n            r, src, doc = self.r, self.src, self.r.doc\n"
  "            source = labels41.attach(r.rel, src.files, self.seed)\n            try:\n",
  "class Truth:\n    \"\"\"The one opening of the label source. scanned: every window of it was delivered; y: the annotations too.\"\"\"\n\n    def __init__(self, r, src, seed):\n"
  "        self.r, self.src, self.seed, self.scanned, self.y, self.selected, self.opened = r, src, seed, None, None, None, False\n\n"
  "    def open(self):\n        need(not self.opened, 'label_source_consumed')\n        r, src, doc = self.r, self.src, self.r.doc\n"
  "        self.source = labels41.attach(r.rel, src.files, self.seed)\n        self.source.ready()\n"
  "        need(self.seed != c.SEEDS[0] or time.time_ns() < doc['expires_ns'], 'not_valid_now')\n"
  "        for s in ('SIGHUP', 'SIGINT', 'SIGTERM'):\n            if hasattr(signal, s):\n                signal.signal(getattr(signal, s), signal.SIG_IGN)\n"
  "        try:\n"),
 ("                put(r.path('ACCESS', self.seed), wire(dict(\n"
  "                    seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],\n"
  "                    ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))\n"
  "            except FileExistsError:\n                raise Refused('attempt_consumed')\n            self.opened = True\n"
  "            for s in ('SIGHUP', 'SIGINT', 'SIGTERM'):\n                if hasattr(signal, s):\n                    signal.signal(getattr(signal, s), signal.SIG_IGN)\n"
  "            y = []\n"
  "            for i, (sid, valid, t) in enumerate(source.scan([dict(scenario_id=f.sid, sdc_id=f.ego, superset_index=src.origin[i]) for i, f in enumerate(src.fixed)])):\n"
  "                need(i < len(src.ids) and sid == src.ids[i] and np.shape(valid) == (30,) and np.asarray(valid).all(), 'label_window')\n"
  "                t = np.array(t, dtype=np.float64)\n                need(t.shape == (30, 2) and np.isfinite(t).all(), 'label_window')\n                y.append(t)\n"
  "            need(len(y) == len(src.ids), 'label_count')\n            found = source.annotations(src.ids)\n"
  "            absent = frozenset() if doc['science']['annotation_absent'] == 'empty_set' else None\n"
  "            self.selected = [frozenset(found[s]['selected']) if s in found else absent for s in src.ids]\n"
  "            self.unannotated = sum(s not in found for s in src.ids)\n            self.y = y\n        return self.y\n",
  "            put(r.path('ACCESS', self.seed), wire(dict(\n"
  "                seed=self.seed, attempt=1, at=c.clock(), run=doc['run'], release=r.rel.sha, purpose=doc['kind'], labels=doc['labels'],\n"
  "                ledgers={k: doc['ledgers'][str(self.seed)][k] for k in ('F', 'C', 'O', 'O_CERT')}, shared_log=doc['access_log'])))\n"
  "        except FileExistsError:\n            raise Refused('attempt_consumed')\n        self.opened = True\n        y = []\n"
  "        for i, (sid, valid, t) in enumerate(self.source.scan([dict(scenario_id=f.sid, sdc_id=f.ego, superset_index=src.origin[i]) for i, f in enumerate(src.fixed)])):\n"
  "            need(i < len(src.ids) and sid == src.ids[i] and np.shape(valid) == (30,) and np.asarray(valid).all(), 'label_window')\n"
  "            t = np.array(t, dtype=np.float64)\n            need(t.shape == (30, 2) and np.isfinite(t).all(), 'label_window')\n            y.append(t)\n"
  "        need(len(y) == len(src.ids), 'label_count')\n        self.scanned = y\n\n"
  "    def take(self):\n        if self.y is None:\n            if self.scanned is None:\n                self.open()\n            ids = self.src.ids\n"
  "            found = self.source.annotations(ids)\n"
  "            absent = frozenset() if self.r.doc['science']['annotation_absent'] == 'empty_set' else None\n"
  "            self.selected = [frozenset(found[s]['selected']) if s in found else absent for s in ids]\n"
  "            self.unannotated = sum(s not in found for s in ids)\n            self.y = self.scanned\n        return self.y\n\n\n"
  "def acceptance(r, seed, folders):\n    k = 1 + len(list(r.admin.glob('CHECK_%d_*' % seed)))\n"
  "    p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_records40.py'), *map(str, folders)], capture_output=True)\n"
  "    put(r.path('CHECK', seed, k), wire(dict(rc=p.returncode, folders=[str(f) for f in folders],\n"
  "                                            out=p.stdout.decode('utf-8', 'replace'), err=p.stderr.decode('utf-8', 'replace')[-4000:])))\n    return p.returncode\n"),
 ("        sink, where = self.folder('stage')\n", "        sink, where = self.folder('stage')\n"),
 ("        new = fresh(base, '%s_%02d' % (kind, k))\n        return Sink(new, self.log), new\n",
  "        new = fresh(base, '%s_%02d' % (kind, k))\n"
  "        log = c.line(self.r.spare / ('STORE_%d.jsonl' % self.seed)) if spare else self.log     # each disk carries its own line\n        return Sink(new, log), new\n"),
 ("    def accept(self):\n        k = 1 + len(list(self.r.admin.glob('CHECK_%d_*' % self.seed)))\n"
  "        p = subprocess.run([sys.executable, '-B', '-s', str(c.HERE / 'check_records40.py'), *map(str, self.folders)], capture_output=True)\n"
  "        put(self.r.path('CHECK', self.seed, k), wire(dict(rc=p.returncode, folders=[str(f) for f in self.folders],\n"
  "                                                          out=p.stdout.decode('utf-8', 'replace'), err=p.stderr.decode('utf-8', 'replace')[-4000:])))\n        return p.returncode\n\n",
  "    def state(self, out):\n        \"\"\"Digests and states, no result: what 'close' needs if the process dies from here on.\"\"\"\n"
  "        return dict(release=self.r.rel.sha, seed=self.seed, handed=staged.handed(out), folders=[str(f) for f in self.folders], unannotated=self.truth.unannotated)\n\n"),
 ("        kept = False\n", "        kept, tried = False, 0.\n"),
 ("            if not kept:                                 # a full disk must not end the wait\n                try:\n",
  "            if not kept and time.time() - tried > 60:    # a full disk must not end the wait, nor fill with parts of this file\n                tried = time.time()\n                try:\n"),
 ("('stage', 'end') if self.truth.y is not None else ('end',)", "('stage', 'end') if self.truth.scanned is not None else ('end',)"),
 ("            try:\n                rc, why = self.accept(), 'none'\n",
  "            try:\n                put(self.r.path('STATE', self.seed), wire(self.state(out)))\n            except OSError:                              # there already, or no room: the process still has it all\n                pass\n"
  "            try:\n                rc, why = acceptance(self.r, self.seed, self.folders), 'none'\n"),
 ("self.wait('acceptance_refused', ('check', 'accept', 'end'), rc=rc, fault=why)", "self.wait('acceptance_refused', ('check', 'end') if rc == -1 else ('check', 'accept', 'end'), rc=rc, fault=why)"),
 ("        done = dict(release=self.r.rel.sha, seed=self.seed, handed=staged.handed(out), folders=[str(f) for f in self.folders], acceptance=rc, judged=judged,\n"
  "                    unannotated=self.truth.unannotated, files=self.src.files.files,",
  "        done = dict(self.state(out), acceptance=rc, judged=judged, closed='by the process of the read', files=self.src.files.files,"),
 ("if __name__ == '__main__':\n    seed, s = int(sys.argv[3]), None\n    try:\n        need(seed in c.SEEDS, 'seed')\n        s = Seed(c.release(sys.argv[1], sys.argv[2]), seed)\n        rc = s.run()\n",
  "def close(rel, seed):\n    \"\"\"The process of the read died after its last record. Nothing is computed; an acceptance that refuses is left to a person.\"\"\"\n"
  "    r = c.Run(rel)\n    x = read_json(r.path('STATE', seed))\n"
  "    need(x['release'] == rel.sha and x['seed'] == seed and r.path('ACCESS', seed).exists() and not r.path('HANDED', seed).exists(), 'nothing_to_close')\n"
  "    rc = acceptance(r, seed, x['folders'])\n    need(rc in (0, 3), 'acceptance_refused')\n"
  "    put(r.path('HANDED', seed), wire(dict(x, acceptance=rc, judged='none', closed='from the sealed records, after the process of the read had died')))\n"
  "    c.say(step='seed', seed=seed, state='handed, closed from the sealed records', rc=rc)\n    return 0\n\n\n"
  "if __name__ == '__main__':\n    seed, s = int(sys.argv[3]), None\n    try:\n        need(seed in c.SEEDS and sys.argv[4:] in ([], ['close']), 'seed')\n"
  "        rel = c.release(sys.argv[1], sys.argv[2])\n        alive = c.lock(c.Run(rel).admin / ('ALIVE_%d' % seed), 'seed_is_running')\n"
  "        if sys.argv[4:]:\n            rc = close(rel, seed)\n        else:\n            s = Seed(rel, seed)\n            rc = s.run()\n"))
print('ok')
