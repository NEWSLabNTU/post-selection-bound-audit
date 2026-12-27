"""Label sources of one seed. attach() takes the kind the release names; which kinds a real release may name stands in release41.ATTACHED.
A source is made with what it will be asked for (rows()) and offers three things, in this order:
  ready()           raises Refused unless all it will open is there, readable and reached through no link, and fits the windows; it opens
                    no label. It is asked for every seed in the label-free pass and once more right before the access record
  scan(rows)        the same rows, in roster order; yields (sid, valid (30,) bool, y (30,2) float64)
  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; ids as text, as in the stage list; a window without an
                    annotation is not in it. Any other form is refused, and by then the labels are open
scan() is called once, whatever happens. annotations() may be asked again only if it raised.
The caller writes the access record before scan(). A new source is a class here, its name in KINDS, and in release41.ATTACHED a function that
checks the form of the release's entry and gives its paths.
A run of the label-free pass alone has no source: attach() refuses its release, and close() shuts this module for the rest of the process."""
import json
import os
import pickle
import re
import stat
import struct
import sys
import time
from contextlib import contextmanager
from io import BytesIO
from pathlib import Path
from types import ModuleType

import numpy as np

from store41 import Refused, digest, need

STATE = ('position', 'length', 'width', 'height', 'heading', 'velocity', 'valid')
STEPS = 81                                               # past 21, future 60: the span both builders cut
NEAR = 1e-4                                              # m and, for sine and cosine, 1. The same arithmetic on the same file leaves 0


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


def rows(src):
    """What a source is asked for, in roster order: the names of a window and what the model was fed of it. src.histories() comes first."""
    return [dict(scenario_id=sid, sdc_id=slots[0], superset_index=k, slots=slots, center=c, history=h)
            for (sid, slots, *_), k, c, h in zip(src.fixed.rows, src.origin, src.center, src.history)]


def there(path):
    """Looked at, not opened."""
    try:
        p = Path(path)                                   # ledger41.Files refuses a link, but only when it opens
        return p.resolve(strict=True) == p and stat.S_ISREG(os.lstat(p).st_mode) and os.access(p, os.R_OK)
    except OSError:
        return False


@contextmanager
def closed(word):
    """A malformed file is a refusal with a fixed word; the text of a foreign exception may hold a name or a value."""
    try:
        yield
    except (Refused, MemoryError):
        raise
    except Exception:
        raise Refused(word) from None


class MadeUp:
    """Made-up truth and annotations of a rehearsal, one pair of files per seed."""

    def __init__(self, files, entry, seed, asked):
        self.files, self.entry, self.used = files, entry['seeds'][str(seed)], []

    def once(self, name):
        need(name not in self.used, 'label_source_consumed')
        self.used.append(name)

    def ready(self):
        need(all(there(x['path']) for x in self.entry.values()), 'label_source_absent')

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


class Plain(dict):
    """May carry attributes of its own, as the converter's class may."""


class Scene(pickle.Unpickler):
    """Arrays and plain containers. If the converter kept its own dictionary class, it is read as a dictionary, so that MetaDrive is not asked for."""

    def find_class(self, module, name):
        return Plain if (module, name) == ('metadrive.scenario.scenario_description', 'ScenarioDescription') else super().find_class(module, name)


def spot(e):
    """The line of this file where a window was refused."""
    t, line = (e.__context__ or e).__traceback__, 0
    while t:
        if t.tb_frame.f_code.co_name in ('window', 'states', 'read'):
            line = t.tb_lineno
        t = t.tb_next
    return line


def on_time(ts, at):
    """Every step of 0.1 s from the anchor, to less than half a step."""
    return bool((np.abs(ts - ts[at] - .1 * (np.arange(len(ts)) - at)) < .05).all())


def states(tracks):
    """(objects, 81, 10): x, y, z, length, width, height, heading, vx, vy, valid of every track, as BaseDataset.preprocess() stacks them."""
    out = []
    for t in tracks.values():
        s = {k: v[:, None] if v.ndim == 1 else v for k, v in ((k, t['state'][k]) for k in STATE)}
        a = np.concatenate([s[k] for k in STATE], axis=-1)
        need(len(a) >= STEPS, 'label_time')              # a shorter one is padded in front there, which moves every frame
        out.append(a[:STEPS])
    return np.stack(out)


def centred(x, c):
    """BaseDataset.transform_trajs_to_center_coords() for one center c (1, 10): the same operations in the same order on the same shapes, for a
    float32 product may differ in its last bit with the shape. The velocity is left as it is."""
    n, t, d = x.shape
    x = np.tile(x[None], (1, 1, 1, 1))
    x[:, :, :, 0:3] -= c[:, None, None, 0:3]
    cos, sin = np.cos(-c[:, 6]), np.sin(-c[:, 6])
    turn = np.stack((cos, sin, -sin, cos), axis=1).reshape(-1, 2, 2)
    x[:, :, :, 0:2] = np.matmul(x[:, :, :, 0:2].reshape(1, -1, 2), turn).reshape(1, n, t, 2)
    x[:, :, :, 6] -= c[:, 6][:, None, None]
    return x[0]


def framed(data):
    """TFRecord: length, its check sum, the message, its check sum. The digest of the file stands for the check sums."""
    i = 0
    while i < len(data):
        need(i + 12 <= len(data), 'annotation_record')
        n, = struct.unpack_from('<Q', data, i)
        need(i + 12 + n + 4 <= len(data), 'annotation_record')
        yield data[i + 12:i + 12 + n]
        i += 12 + n + 4


class Converted:
    """The converted scenes and the causal labels, by the bindings of the Wayformer first read, the same for the three seeds.
    The ego track goes through the arithmetic of UniTraj base_dataset.py c190bd89 (:174-198, :544-549, :584-598, :676-698), which made the inputs
    of the model. A window is given out only if the same scene, by the same functions, gives back what the model was fed: the state of the
    ego at frame 20 in the world and the times to the last bit, the masks, and the past of every object in the slots.
    The frames are taken by their number, as there; windows with a time off the 0.1 s grid, before or behind the anchor, are counted, not refused.
    A window that is refused does not end the scan: the others are looked through, none is given out any more, and 'wrong' says how many
    windows were refused, by which word, at which line.
    read_again counts every asking for a label file beyond its first; told() is called at each."""
    TRIES, PAUSE_S = 10, 3.

    def __init__(self, files, entry, seed, asked):
        self.files, self.entry, self.asked, self.used = files, entry, asked, []
        self.fit = dict(windows=0, to_the_bit=0, largest=0., past_off_the_grid=0, future_off_the_grid=0, read_again=0)
        self.wrong, self.pauses = {}, 60                 # in the whole read, or a dead disk would hold it for days
        self.asks, self.told = 0, lambda: None

    def once(self, name):
        need(name not in self.used, 'label_source_consumed')
        self.used.append(name)

    def repeated(self):
        self.fit['read_again'] += 1
        self.told()

    def again(self, do, *x):
        """A passing fault of the disk or of the memory must not end the only read. Nothing of the window or file was given to anybody yet. A wrong
        digest or a file that changes is refused at once."""
        for k in range(1, self.TRIES + 1):
            try:
                return do(*x)
            except (Refused, MemoryError) as e:
                if k == self.TRIES or not self.pauses or isinstance(e, Refused) and str(e) != 'file_unreadable':
                    raise
            self.pauses -= 1
            self.repeated()
            time.sleep(self.PAUSE_S)

    def known(self):
        """All that can be asked without looking at a label file: the bindings and the past the model was fed."""
        e = self.entry
        need(self.asked, 'label_roster')
        with closed('label_bindings'):
            d = json.loads(self.files.get(e['bindings']['path'], e['bindings']['sha256']))
            a, self.scenes, self.tracks = d['annotations'], d['locators'], d['annotations']['track_id_counts']
            need((a['path'], a['sha256'], Path(a['proto_dir'])) == (e['annotations']['path'], e['annotations']['sha256'], Path(e['proto']['path']).parent), 'label_bindings')
            self.paths = paths = set()
            self.fit['past_off_the_grid'] = 0
            for r in self.asked:
                sid, ego = r['scenario_id'], r['sdc_id']
                x, count = self.scenes[sid], self.tracks[sid]
                p = Path(x['path'])
                need((x['scenario_id'], str(x['sdc_id'])) == (sid, ego) and digest(x['sha256']) and str(p) == x['path'] and p.suffix == '.pkl', 'label_bindings')
                need(p.parent.parent == Path(e['converted_root']) and p not in paths and count[ego] == 1, 'label_bindings')
                need(all(type(k) is str and type(v) is int and v > 0 for k, v in count.items()) and all(s in count for s in r['slots'] if s is not None), 'label_bindings')
                paths.add(p)
                h, seen = r['history']                   # the frame of the forecasts is the ego at frame 20, looking along x
                need(r['center'][9] == 1 and seen[0, 20] and not h[0, 20, :2].any() and tuple(h[0, 20, 33:35]) == (0, 1), 'label_frame')
                ts = np.where(seen[0], h[0, :, 32], h[0, 20, 32] + .1 * (np.arange(21) - 20))
                self.fit['past_off_the_grid'] += not on_time(ts, 20)

    def ready(self):
        e = self.entry
        self.known()
        need(all(map(there, (*sorted(self.paths), e['annotations']['path']))), 'label_source_absent')
        with closed('label_proto'):                      # a program, not a label: whatever it lacks shows here, before the access record
            name, p = 'causal_labels_pb2', e['proto']
            module = ModuleType(name)
            module.__file__ = p['path']
            sys.modules[name] = module
            exec(compile(self.files.get(p['path'], p['sha256']), p['path'], 'exec'), vars(module))
            self.message = module.CausalLabels
            self.message()

    def scan(self, rows):
        need([r['scenario_id'] for r in rows] == [r['scenario_id'] for r in self.asked], 'label_roster')
        self.once('scan')
        first = None
        for r in rows:
            try:
                with closed('label_scene'):
                    valid, y = self.again(self.window, r)
            except Refused as e:
                first, at = first or str(e), '%s, line %d' % (e, spot(e))
                self.wrong[at] = self.wrong.get(at, 0) + 1
                continue
            if not first:
                yield r['scenario_id'], valid, y
        need(not first, first)

    def window(self, r):
        sid, ego, (h, seen) = r['scenario_id'], r['sdc_id'], r['history']
        x = self.scenes[sid]
        scene = Scene(BytesIO(self.files.get(x['path'], x['sha256']))).load()       # the bytes that were hashed
        meta, tracks = scene['metadata'], scene['tracks']
        need(scene['id'] == meta['scenario_id'] == sid and str(meta['sdc_id']) == ego and ego in tracks, 'label_scene')
        names = {k: j for j, k in enumerate(tracks)}
        j, k = names[ego], [names[s] for s in r['slots'] if s is not None]
        n, full = len(k), states(tracks)
        c, ts = full[j:j + 1, 20], np.array(meta['ts'][:51], np.float32)
        need(np.array_equal(c[0].astype(np.float32), r['center']), 'label_frame')
        need(ts.shape == (51,) and np.array_equal(ts[:21][seen[0]], h[0, seen[0], 32]), 'label_time')
        past = centred(full[:, :21], c)[k]
        need(np.array_equal(past[:, :, 9] != 0, seen[:n]) and not seen[n:].any(), 'label_frame')
        past = np.concatenate([past[:, :, 0:2], np.sin(past[:, :, 6:7]), np.cos(past[:, :, 6:7])], axis=-1).astype(np.float32)
        fed = h[:n][:, :, [0, 1, 33, 34]]
        off = float(np.abs(past.astype(float) - fed)[seen[:n]].max())
        future = centred(full[:, 21:].astype(np.float32), c)[j, :30]         # cast first, as there
        self.fit.update(windows=self.fit['windows'] + 1, to_the_bit=self.fit['to_the_bit'] + bool(off == 0), largest=max(self.fit['largest'], off),
                        future_off_the_grid=self.fit['future_off_the_grid'] + (not on_time(ts[20:], 0)))
        need(off <= NEAR, 'label_frame')
        need(np.isin(future[:, 9], (0, 1)).all(), 'label_scene')
        need(future[:, 9].all() and np.isfinite(future[:, 0:2]).all(), 'label_window')
        return future[:, 9] != 0, future[:, 0:2].astype(np.float64)

    def annotations(self, ids):
        need(self.used == ['scan'], 'label_order')
        a, keep, found, out = self.entry['annotations'], set(ids), {}, {}
        self.asks += 1
        if self.asks > 1:                                # by a stage ordered again after the file was refused
            self.repeated()
        with closed('annotation_record'):
            for data in framed(self.again(self.files.get, a['path'], a['sha256'])):
                m = self.message()
                m.ParseFromString(data)
                need(m.scenario_id, 'annotation_record')
                if m.scenario_id in keep:                                    # the union over the labelers
                    good, bad = found.setdefault(m.scenario_id, (set(), set()))
                    for x in m.labeler_results:
                        for s in x.causal_agent_ids:
                            good.add(str(int(s.strip()))) if re.fullmatch('[0-9]+', s.strip()) else bad.add(s)
            for sid, (good, bad) in found.items():
                chosen = {s for s in good if self.tracks[sid].get(s, 0) == 1}
                out[sid] = dict(selected=chosen, unresolved=len(good) - len(chosen) + len(bad))
        self.once('annotations')
        return out


KINDS = {'made-up': MadeUp, 'womd-converted': Converted}


def attach(rel, files, seed, asked):
    need(not rel.free, 'label_source_in_a_label_free_run')
    kind = rel.doc['labels']['kind']
    need(kind in KINDS and (kind != 'made-up' or rel.mode == 'made-up'), 'label_source_not_attached')
    return KINDS[kind](files, rel.doc['labels'], seed, asked)
