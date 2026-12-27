"""Edit 19: what the independent review of 12-23 found in the program. One block per finding; the number is the reviewer's."""
from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'code'
TODO = {
 'seed41.py': [
  # stops 1: a stage that broke off before its product is compared too; stops 4: what a person let through is not asked again; C is asked about once
  ("""        out, judged = None, 'none'
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
                if not self.truth.opened:
                    raise
                x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None else ('end',), fault=c.fault(e))
                if x['action'] == 'end':
                    return 20
        c.say(step='seed', seed=self.seed, state='stage over', open=staged.unfinished(out), C='sealed' if 'C' in out.receipts else 'absent')
        self.note(out)
        tries = 0
        while True:
            while staged.unfinished(out):
""", """        out, judged, without_C, let, broken = None, 'none', False, set(), []
        while out is None:
            try:
                out = self.stage()
            except BaseException as e:
                if not self.truth.opened:
                    raise
                broken += self.folders
                x = self.wait('stage_failed', ('stage', 'end') if self.truth.scanned is not None else ('end',), fault=c.fault(e), windows=getattr(self.truth.source, 'wrong', {}))
                if x['action'] == 'end':
                    return 20
        c.say(step='seed', seed=self.seed, state='stage over', open=staged.unfinished(out), C='sealed' if 'C' in out.receipts else 'absent')
        self.told_apart(a for f in broken for a in unlike(sealed([f]), sealed(self.folders)))
        self.note(out)
        if self.differs:                                 # what the stage before had sealed when it broke off is not what this one says
            x = self.wait('F_differs', ('accept', 'end'), fault=dict(kind='none', category='F_differs', where=[]), differs=self.differs)
            if x['action'] == 'end':
                return 20
            judged = sha(wire(x))
        tries = 0
        while True:
            while set(staged.unfinished(out)) - let:
"""),
  ("""                if staged.unfinished(out) and tries >= BY_ITSELF:
""", """                if set(staged.unfinished(out)) - let and tries >= BY_ITSELF:
"""),
  ("""                    if x['action'] == 'accept':
                        break
            if out.failure and judged == 'none':         # in a live stage only C sets it
                new, x = self.no_C(out)
                if new:
                    out, tries = new, 0
""", """                    if x['action'] == 'accept':
                        let = set(staged.unfinished(out))
            if out.failure and not without_C:            # in a live stage only C sets it
                new, x = self.no_C(out)
                if new:
                    out, tries, let = new, 0, set()
"""),
  ("""                    return 20
                judged = sha(wire(x))
            self.note(out)
""", """                    return 20
                judged, without_C = sha(wire(x)), True
            self.note(out)
"""),
  # stops 3: finish() is tried for the stage given again as for a first one, and the HOLD names the records; stops 6: where C broke off
  ("""        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(kind=out.failure, category='C', where=[])
""", """        first, state, words, why = self.folders, 'C_failed', ('stage', 'accept'), dict(category='C', **out.failure_at)
"""),
  ("""                try:
                    new = self.stage()
                finally:                                 # also what it sealed before it broke off
                    self.differs = unlike(sealed(first), sealed(self.folders))
                whole = gives_back(sealed(first), sealed(self.folders))
                if whole and not new.failure:
                    return new, None
                why = dict(kind=new.failure or 'none', category='C' if new.failure else 'F_differs' if self.differs else 'F_not_whole', where=[])
            except BaseException as e:
                why = c.fault(e)
            if self.differs:
""", """                other = []
                try:
                    new = self.stage()
                    for _ in range(0 if new.failure else BY_ITSELF):
                        if staged.unfinished(new):       # a passing fault of one record, as after a first stage
                            try:
                                self.finish(new)
                            except BaseException:
                                pass
                finally:                                 # also what it sealed before it broke off
                    was, now = sealed(first), sealed(self.folders)
                    other = unlike(was, now)
                    self.told_apart(other)
                if gives_back(was, now) and not new.failure:
                    return new, None
                why = dict(category='C', **new.failure_at) if new.failure else dict(
                    kind='none', category='F_differs' if other else 'F_not_whole', where=[], records=sorted(set(said(was)) - set(said(now)) - {'F_decision'}))
            except BaseException as e:
                why = c.fault(e)
            if other:
"""),
  ("""    def no_C(self, out):
""", """    def told_apart(self, arms):
        \"\"\"Adds to differs, which is never emptied: what came out otherwise once stays in every STATE and in the hand-over.\"\"\"
        self.differs = [a for a in ARMS if a in {*self.differs, *arms}]

    def no_C(self, out):
"""),
  ("    differs = []                                         # records of F that a stage given again for C did not give back as they were sealed\n",
   "    differs = []                                         # records of F that a stage given again did not give back as they were sealed\n"),
  # stops 2: also where the stage given again has no product
  ("""        if staged.kept(at, 'F_product'):
            found.append((folders, {arm: first_line(p) for arm, p in at.items()}))
    need(found, 'spare_disk_absent' if away else 'nothing_to_close')
""", """        every.append((folders, {arm: first_line(p) for arm, p in at.items()}))
    found = [y for y in every if staged.kept(y[1], 'F_product')]
    need(found, 'spare_disk_absent' if away else 'nothing_to_close')
"""),
  ("""    found = []
    for where in stages:
""", """    every = []
    for where in stages:
"""),
  ("    differs = sorted({a for f, s in found if f[0] != folders[0] for a in unlike(seen, s)})\n",
   "    differs = sorted({a for f, s in every if f[0] != folders[0] for a in unlike(seen, s)})      # also of a stage that broke off without a product\n"),
  # stops 5
  ("""        need(rc != -1 and staged.kept(x['handed']['receipts'], 'F_product'), 'acceptance_refused')
""", """        need(rc != -1, 'acceptance_gave_no_verdict')     # killed or broken off: the same line may be given again
        need(staged.kept(x['handed']['receipts'], 'F_product'), 'acceptance_refused')
"""),
  # labels 7
  ("""            self.unannotated = self.annotated.count(False)
""", """            self.unannotated, self.unresolved = self.annotated.count(False), sum(a['unresolved'] for a in found.values())
"""),
  ("unannotated=self.truth.unannotated,\n", "unannotated=self.truth.unannotated, unresolved=self.truth.unresolved,\n"),
  ("unannotated=x['unannotated'] if x else 'not known',\n", "unannotated=x['unannotated'] if x else 'not known', unresolved=x.get('unresolved', 'not known') if x else 'not known',\n"),
 ],
 'staged_r11.py': [
  ("import json\nimport numpy as np\n", "import json\nimport traceback\nimport numpy as np\n"),
  ("projection=None,profile=None,profile_C=None,endpoint=None,held=None,stored={})\n", "projection=None,profile=None,profile_C=None,endpoint=None,held=None,stored={},failure_at=None)\n"),
  ("""        out.failure=type(e).__name__
""", """        out.failure=type(e).__name__
        # for a person who has to say whether it is worth repeating: places, and the fixed word of a refusal
        out.failure_at=dict(kind=out.failure,word=str(e) if out.failure=='Refused' else 'none',
                            where=[[t.filename.replace('\\\\','/').rsplit('/',1)[-1],t.lineno,t.name] for t in traceback.extract_tb(e.__traceback__,lookup_lines=False)][-6:])
"""),
 ],
 'labels41.py': [
  ("import sys\nfrom contextlib", "import sys\nimport time\nfrom contextlib"),
  ("""def on_time(ts, at):
""", """def spot(e):
    \"\"\"The line of this file where a window was refused.\"\"\"
    t, line = (e.__context__ or e).__traceback__, 0
    while t:
        if t.tb_frame.f_code.co_name in ('window', 'states', 'read'):
            line = t.tb_lineno
        t = t.tb_next
    return line


def on_time(ts, at):
"""),
  ("""        return dict if (module, name) ==""", """        return Plain if (module, name) =="""),
  ("""class Scene(pickle.Unpickler):
""", """class Plain(dict):
    \"\"\"May carry attributes of its own, as the converter's class may.\"\"\"


class Scene(pickle.Unpickler):
"""),
  ("""    ego at frame 20 in the world and the times to the last bit, the masks, and the past of every object in the slots.\"\"\"
""", """    ego at frame 20 in the world and the times to the last bit, the masks, and the past of every object in the slots.
    The thirty steps behind the anchor are taken by their number, as there; a time that is off the 0.1 s grid is counted, not refused.
    A window that is refused does not end the scan: the others are looked through, none is given out any more, and 'wrong' says how many
    windows were refused, by which word, at which line.\"\"\"
    TRIES, PAUSE_S = 10, 3.
"""),
  ("""        self.fit = dict(windows=0, to_the_bit=0, largest=0.)
""", """        self.fit = dict(windows=0, to_the_bit=0, largest=0., future_off_the_grid=0, read_again=0)
        self.wrong, self.pauses = {}, 60                 # in the whole read, or a dead disk would hold it for days
"""),
  ("""    def ready(self):
        e = self.entry
        need(self.asked, 'label_roster')
        with closed('label_bindings'):
""", """    def read(self, x):
        \"\"\"A passing fault of the disk or of the memory must not end the only read. Nothing of the file was given to anybody yet. A wrong
        digest or a file that changes is refused at once.\"\"\"
        for k in range(1, self.TRIES + 1):
            try:
                return self.files.get(x['path'], x['sha256'])
            except (Refused, MemoryError) as e:
                if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable':
                    raise
            self.pauses -= 1
            self.fit['read_again'] += 1
            time.sleep(self.PAUSE_S)

    def known(self):
        \"\"\"All that can be asked without looking at a label file: the bindings and the past the model was fed.\"\"\"
        e = self.entry
        need(self.asked, 'label_roster')
        with closed('label_bindings'):
"""),
  ("""            need((a['path'], a['sha256'], a['proto_dir']) == (e['annotations']['path'], e['annotations']['sha256'], str(Path(e['proto']['path']).parent)), 'label_bindings')
            paths = set()
""", """            need((a['path'], a['sha256'], Path(a['proto_dir'])) == (e['annotations']['path'], e['annotations']['sha256'], Path(e['proto']['path']).parent), 'label_bindings')
            self.paths = paths = set()
"""),
  ("need((x['scenario_id'], x['sdc_id']) == (sid, ego) and", "need((x['scenario_id'], str(x['sdc_id'])) == (sid, ego) and"),
  ("""                need(all(type(k) is str and type(v) is int and v > 0 for k, v in count.items()), 'label_bindings')
""", """                need(all(type(k) is str and type(v) is int and v > 0 for k, v in count.items()) and all(s in count for s in r['slots'] if s is not None), 'label_bindings')
"""),
  ("""        need(all(map(there, (*sorted(paths), a['path']))), 'label_source_absent')
""", """
    def ready(self):
        e = self.entry
        self.known()
        need(all(map(there, (*sorted(self.paths), e['annotations']['path']))), 'label_source_absent')
"""),
  ("""        for r in rows:
            with closed('label_scene'):
                valid, y = self.window(r)
            yield r['scenario_id'], valid, y
""", """        first = None
        for r in rows:
            try:
                with closed('label_scene'):
                    valid, y = self.window(r)
            except Refused as e:
                first, at = first or str(e), '%s, line %d' % (e, spot(e))
                self.wrong[at] = self.wrong.get(at, 0) + 1
                continue
            if not first:
                yield r['scenario_id'], valid, y
        need(not first, first)
"""),
  ("        scene = Scene(BytesIO(self.files.get(x['path'], x['sha256']))).load()       # the bytes that were hashed\n",
   "        scene = Scene(BytesIO(self.read(x))).load()       # the bytes that were hashed\n"),
  ("        need(ts.shape == (51,) and on_time(ts, 20) and np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')\n",
   "        need(ts.shape == (51,) and np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')\n"),
  ("""        self.fit = dict(windows=self.fit['windows'] + 1, to_the_bit=self.fit['to_the_bit'] + bool(off == 0), largest=max(self.fit['largest'], off))
""", """        self.fit.update(windows=self.fit['windows'] + 1, to_the_bit=self.fit['to_the_bit'] + bool(off == 0), largest=max(self.fit['largest'], off),
                        future_off_the_grid=self.fit['future_off_the_grid'] + (not on_time(ts, 20)))
"""),
  ("            for data in framed(self.files.get(a['path'], a['sha256'])):\n", "            for data in framed(self.read(a)):\n"),
 ],
 'ledger41.py': [
  ("from time import perf_counter\n", "from time import perf_counter, sleep\n"),
  ("""class Files:
    \"\"\"Bytes by path and digest, never by path alone.\"\"\"
""", """def rest(n, spent):
    \"\"\"An optional brake for a disk that others need: the file named by FIRST_READ_PACE holds the MB/s one process may read, and may be changed at any
    time. Without that name, that file or a number in it nothing happens. It only sleeps.\"\"\"
    try:
        with open(os.environ['FIRST_READ_PACE']) as f:
            rate = float(f.read())
    except (KeyError, OSError, ValueError):
        return
    if rate > 0:
        sleep(min(60., max(0., n / 1e6 / rate - spent)))


class Files:
    \"\"\"Bytes by path and digest, never by path alone.\"\"\"
"""),
  ("""        self.files += 1
        self.bytes += len(data)
        return data


def latest_pair""", """        self.files += 1
        self.bytes += len(data)
        rest(len(data), perf_counter() - t)
        return data


def latest_pair"""),
 ],
 'parent41.py': [
  ("    keep = ('HOME', 'PATH', 'SYSTEMROOT', 'TEMP', 'TMP')\n", "    keep = ('HOME', 'PATH', 'SYSTEMROOT', 'TEMP', 'TMP', 'FIRST_READ_PACE')      # the last: ledger41.rest(), a brake for the disk\n"),
  ("""        todo = [s for s in c.SEEDS if not r.path('PRELABEL', s).exists()]
""", """        todo = [s for s in c.SEEDS if not r.path('PRELABEL', s).exists()]
        need(rel.mode == 'made-up' or c.available_gb() >= 6 * len(todo) + 4, 'memory')       # one pass took 5.9 GB
"""),
 ],
 'prelabel41.py': [
  ("""label_source='none, closed' if rel.free else 'asked, not opened', **apart.document(tol, worst))
""", """label_source='none, closed' if rel.free else 'asked, not opened', unrecorded=dict(z.unrecorded), **apart.document(tol, worst))
"""),
  ("""state='accepted', seconds=out['seconds'], peak_mb=out['peak_mb'])
""", """state='accepted', seconds=out['seconds'], peak_mb=out['peak_mb'], unrecorded=out['unrecorded'])     # {}: F_decision too could be made and written
"""),
 ],
 'release41.py': [
  ("""        absolute(x['path'])
        need(text(x['instruction']), 'access_log')
""", """        need(text(x['path']) and text(x['instruction']), 'access_log')     # it lies on the PC; no program opens it
"""),
  ("""\"\"\"First read of MTR WOMD: the release of one run, checked before anything else happens. Offline candidate. It issues nothing, and
in real mode it accepts nothing: ATTACHED names no label source, so a real release that is right in everything ends there.
""", """\"\"\"First read of MTR WOMD: the release of one run, checked before anything else happens. It issues nothing. In real mode the only label
source it accepts is the one of the Wayformer first read, at its places and with its digests (ATTACHED, the_first_read); a real release that is
right in everything passes, and the read can then be started.
"""),
 ],
}
for name, pairs in TODO.items():
    p = R / name
    t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a[:120])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
    print(name, len(pairs))
