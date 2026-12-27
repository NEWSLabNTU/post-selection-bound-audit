"""Label source of one seed. No real source is attached here: attach() refuses every release that is not made up.
A source offers three things, in this order:
  ready()           raises Refused('label_source_absent') unless all it will open is there, readable and reached through no link; it opens
                    nothing. It is asked for every seed in the label-free pass and once more right before the access record
  scan(rows)        rows = [dict(scenario_id, sdc_id, superset_index)] in roster order; yields (sid, valid (30,) bool, y (30,2) float64)
  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; ids as text, as in the stage list; a window without an
                    annotation is not in it. Any other form is refused, and by then the labels are open
scan() is called once, whatever happens. annotations() may be asked again only if it raised.
The caller writes the access record before scan(). Whoever attaches a real source adds a class here and, in release41.ATTACHED, its name
with a function that checks the form of the release's entry for all three seeds; and nothing else.
A run of the label-free pass alone has no source: attach() refuses its release, and close() shuts this module for the rest of the process."""
import json
import os
import stat
import sys
from io import BytesIO
from pathlib import Path

import numpy as np

from store41 import need


class Called(BaseException):
    """A label was asked for in a run without a label source. Not an Exception, so that no 'except Exception' on the way can swallow it."""


def close(places):
    """From here on, in this process and for good: attach(), the making of any source of this module, and every opening of a file below places,
    links resolved, raise Called. It does not see what a library written in C opens by itself (HDF5, TensorFlow)."""
    def refuse(*_, **__):
        raise Called('label_source_in_a_label_free_run')

    def watch(event, args):
        if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.path.normcase(os.path.realpath(os.fsdecode(args[0])))
            if any(p == x or p.startswith(x + os.sep) for x in shut):
                refuse()
    shut = [os.path.normcase(os.path.realpath(x)) for x in places]
    for x in list(globals().values()):
        if isinstance(x, type) and x.__module__ == __name__ and x is not Called:
            x.__init__ = refuse
    globals()['attach'] = refuse
    sys.addaudithook(watch)


class MadeUp:
    """Made-up truth and annotations of a rehearsal, one pair of files per seed."""

    def __init__(self, files, entry, seed):
        self.files, self.entry, self.used = files, entry['seeds'][str(seed)], []

    def once(self, name):
        need(name not in self.used, 'label_source_consumed')
        self.used.append(name)

    def ready(self):
        for x in self.entry.values():
            try:
                p = Path(x['path'])                      # ledger41.Files refuses a link, but only when it opens
                ok = p.resolve(strict=True) == p and stat.S_ISREG(os.lstat(p).st_mode) and os.access(p, os.R_OK)
            except OSError:
                ok = False
            need(ok, 'label_source_absent')

    def scan(self, rows):
        self.once('scan')
        t = self.entry['truth']
        with np.load(BytesIO(self.files.get(t['path'], t['sha256'])), allow_pickle=False) as z:
            ids, y, valid = [str(x) for x in z['ids']], z['y'], z['valid']
        need(ids == [r['scenario_id'] for r in rows], 'label_roster')
        for sid, v, t in zip(ids, valid, y):
            yield sid, v, t

    def annotations(self, ids):
        need(self.used == ['scan'], 'label_order')
        a = self.entry['annotations']
        out = json.loads(self.files.get(a['path'], a['sha256']))
        self.once('annotations')
        return {k: dict(selected=set(v['selected']), unresolved=v['unresolved']) for k, v in out.items()}


def attach(rel, files, seed):
    need(not rel.free, 'label_source_in_a_label_free_run')
    need(rel.mode == 'made-up' and rel.doc['labels']['kind'] == 'made-up', 'label_source_not_attached')
    return MadeUp(files, rel.doc['labels'], seed)
