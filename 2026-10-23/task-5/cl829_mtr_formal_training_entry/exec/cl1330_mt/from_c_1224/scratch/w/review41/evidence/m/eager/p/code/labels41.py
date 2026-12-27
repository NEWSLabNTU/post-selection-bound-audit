"""Label source of one seed. No real source is attached here: attach() refuses every release that is not made up.
A source offers two things, each once, in this order:
  scan(rows)        rows = [dict(scenario_id, sdc_id, superset_index)] in roster order; yields (sid, valid (30,) bool, y (30,2) float64)
  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; a window without an annotation is not in it
The caller writes the access record before scan(). Whoever attaches a real source adds a class here, its name in
release41.ATTACHED, and nothing else."""
import json
from io import BytesIO

import numpy as np

from store41 import need


class MadeUp:
    """Made-up truth and annotations of a rehearsal, one pair of files per seed."""

    def __init__(self, files, entry, seed):
        self.files, self.entry, self.used = files, entry['seeds'][str(seed)], []
        t = self.entry['truth']
        self.early = files.get(t['path'], t['sha256'])

    def once(self, name):
        need(name not in self.used, 'label_source_consumed')
        self.used.append(name)

    def scan(self, rows):
        self.once('scan')
        t = self.entry['truth']
        with np.load(BytesIO(self.early), allow_pickle=False) as z:
            ids, y, valid = [str(x) for x in z['ids']], z['y'], z['valid']
        need(ids == [r['scenario_id'] for r in rows], 'label_roster')
        for sid, v, t in zip(ids, valid, y):
            yield sid, v, t

    def annotations(self, ids):
        need(self.used == ['scan'], 'label_order')
        self.once('annotations')
        a = self.entry['annotations']
        out = json.loads(self.files.get(a['path'], a['sha256']))
        return {k: dict(selected=set(v['selected']), unresolved=v['unresolved']) for k, v in out.items()}


def attach(rel, files, seed):
    need(rel.mode == 'made-up' and rel.doc['labels']['kind'] == 'made-up', 'label_source_not_attached')
    return MadeUp(files, rel.doc['labels'], seed)
