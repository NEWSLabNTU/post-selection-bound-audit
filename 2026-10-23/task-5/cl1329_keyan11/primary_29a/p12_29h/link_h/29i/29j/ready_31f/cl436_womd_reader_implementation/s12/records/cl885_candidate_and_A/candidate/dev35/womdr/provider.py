"""Label providers, the selector and the single access per seed (spec 9, 12-13, 26, 43, 49-50, 503; W:124,134; Z:11;
A:553-559; supplement 02 findings 1, 5, 6).

The provider kind is fixed by the entry's --mode before anything resolves a real source, label or annotation path.
`RealProvider` accepts only a `release.VerifiedRelease` for the bound run root; without it the construction counter
stays at zero. Both providers expose the same single-use interface:

  scan(seed, prenative, eligible_hook)  the one pass over the pre-native census in registered order. Yields
                          (scenario_id, valid21_50 (30,) bool, gt (30,2) float64 or None); gt only for a cached scene whose
                          30 bits are all true (only those run the native path)
  annotations(final)      {scenario_id: {'selected': set(track_id), 'unresolved': int}} for annotated scenarios of the
                          final roster only

The seed's attempt is consumed atomically before the first lookup: `consume_attempt` creates run/ACCESS_<seed>.jsonl
exclusively and fsyncs it (a second attempt, from any process, provider or root sharing this run root, finds it and stops).
"""
import contextlib
import io
import json
import os
import re
import struct

import numpy as np

from .common import ReleaseRefused, Stop, now, sha256_bytes, sha256_file


class Boundary:
    """Instrumentation of the real/synthetic boundary (stand-in evidence: zero real constructions and lookups)."""
    real_constructed = 0
    real_lookups = 0
    real_annotation_lookups = 0
    synthetic_scans = {}

    @classmethod
    def snapshot(cls):
        return {'real_constructed': cls.real_constructed, 'real_lookups': cls.real_lookups,
                'real_annotation_lookups': cls.real_annotation_lookups, 'synthetic_scans': dict(cls.synthetic_scans)}


def consume_attempt(run_dir, seed, source_identity, purpose):
    """Atomically consume this seed's single attempt before any lookup (O_CREAT | O_EXCL, then fsync of file and
    directory). Exists already -> stop: no second opening, also after a failed first opening."""
    path = os.path.join(run_dir, 'ACCESS_%d.jsonl' % seed)
    rec = {'seed': seed, 'time': now(), 'source_identity': source_identity, 'purpose': purpose, 'attempt': 1}
    try:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o640)
    except FileExistsError:
        raise Stop('attempt_consumed', 'a prior attempt exists for this seed')
    except OSError:
        raise Stop('access_log_failed', 'access record not created')
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write((json.dumps(rec, sort_keys=True) + '\n').encode('utf-8'))
            f.flush()
            os.fsync(f.fileno())
        if os.name == 'posix':
            dfd = os.open(run_dir, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(dfd)
            finally:
                os.close(dfd)
        elif source_identity.get('provider') == 'real':
            raise OSError('real access requires directory fsync')
    except OSError:
        raise Stop('access_log_failed', 'access record durability was not established')
    return rec


def select_provider(mode, cfg, run_dir, verified=None):
    """Mode is fixed by the caller before any path lookup. 'standin' never touches real locations. 'real' requires the
    VerifiedRelease produced by release.verify_release for this run root (checked again in the constructor)."""
    if mode == 'standin':
        return SyntheticProvider(cfg['standin_truth'], run_dir)
    if mode == 'real':
        return RealProvider(verified, cfg, run_dir)
    raise Stop('provider_mode', 'unknown mode')


def check_source_metadata(verified, prenative, stage0_by):
    """Real mode, before access: locator and annotation *metadata* only (no label payload is opened or hashed).
    One distinct bound source per pre-native scenario, its scenario ID and the stage-0 SDC ID; annotation file binding
    and the trusted track-count join map present for every pre-native scenario that has an annotation entry."""
    loc = verified._locators
    if not isinstance(loc, dict) or set(loc) != {r['scenario_id'] for r in prenative}:
        raise Stop('source_metadata', 'locator map does not cover the pre-native census exactly')
    paths = set()
    for sid, v in loc.items():
        if not isinstance(v, dict) or not isinstance(v.get('path'), str) or not re.fullmatch(r'[0-9a-f]{64}',
                                                                                              str(v.get('sha256'))):
            raise Stop('source_metadata', 'locator fields')
        if v.get('scenario_id') != sid or str(v.get('sdc_id')) != str(stage0_by[sid]['sdc_id']):
            raise Stop('source_metadata', 'locator scenario or SDC differs from the census')
        if v['path'] in paths:
            raise Stop('source_metadata', 'two scenarios share one source')
        paths.add(v['path'])
    ann = verified._annotations
    if not isinstance(ann, dict) or not isinstance(ann.get('path'), str) or \
            not re.fullmatch(r'[0-9a-f]{64}', str(ann.get('sha256'))) or not isinstance(ann.get('proto_dir'), str) or \
            not isinstance(ann.get('track_id_counts'), dict):
        raise Stop('source_metadata', 'annotation binding fields')
    counts = ann['track_id_counts']
    if set(counts) != set(loc):
        raise Stop('source_metadata', 'join map does not cover the pre-native census exactly')
    for sid, c in counts.items():
        # trusted Track.id frequencies from the converter's raw identity rows (convert_shards_cl250.py:47-59): a
        # non-empty mapping of string IDs to positive integers, the SDC itself present exactly once
        if not isinstance(c, dict) or not c or \
                not all(isinstance(k, str) and type(n) is int and n >= 1 for k, n in c.items()) or \
                c.get(str(stage0_by[sid]['sdc_id'])) != 1:
            raise Stop('source_metadata', 'join map entry is not a non-empty mapping of IDs to integer counts')


# ------------------------------------------------------------------------------------------------ synthetic
class SyntheticProvider:
    kind = 'synthetic'

    def __init__(self, spec, run_dir):
        path, want = spec
        self.path = path
        self.sha = sha256_file(path)
        if self.sha != want:
            raise Stop('standin_truth_digest', 'stand-in truth digest')
        self.run_dir = run_dir
        self._scanned = self._scan_done = self._annotated = False
        with np.load(path, allow_pickle=False) as z:
            self.ids = [str(x) for x in z['ids']]
            self.valid = np.asarray(z['valid'])                       # (P, 30) frames 21-50, binary
            self.gt = np.asarray(z['gt'], dtype=np.float64)          # (P, 30, 2); NaN rows for native failures
            self.has_gt = np.asarray(z['has_gt'], dtype=bool)
            ann_ids = [str(x) for x in z['ann_ids']]
            ann_sel = [str(x) for x in z['ann_selected']]
            ann_unres = np.asarray(z['ann_unresolved'], dtype=np.int64)
        self.pos = {w: i for i, w in enumerate(self.ids)}
        self._ann = {}
        for w, sel, u in zip(ann_ids, ann_sel, ann_unres):
            self._ann[w] = {'selected': set(json.loads(sel)), 'unresolved': int(u)}

    def scan(self, seed, prenative):
        if self._scanned:
            raise Stop('second_scan', 'one source scan per seed')
        self._scanned = True
        Boundary.synthetic_scans[seed] = Boundary.synthetic_scans.get(seed, 0) + 1
        if Boundary.synthetic_scans[seed] != 1:
            raise Stop('second_scan', 'one source scan per seed')
        consume_attempt(self.run_dir, seed, {'provider': 'synthetic', 'sha256': self.sha}, 'stand-in scoring')
        for row in prenative:
            i = self.pos.get(row['scenario_id'])
            if i is None:
                raise Stop('missing_source', 'pre-native scene without source record')
            v = self.valid[i]
            if v.shape != (30,) or not np.isin(v, (0, 1)).all():
                raise Stop('source_shape', 'validity must be exactly 30 binary bits')
            v = v.astype(bool)
            gt = None
            if row.get('cached') and v.all():
                g = self.gt[i]
                if not self.has_gt[i] or g.shape != (30, 2) or not np.isfinite(g).all():
                    raise Stop('native_path', 'native target missing or not finite')
                gt = np.array(g, dtype=np.float64, copy=True)
            yield row['scenario_id'], v.copy(), gt
        self._scan_done = True

    def annotations(self, final):
        if not self._scan_done:
            raise Stop('annotation_order', 'annotations only after this provider completed its scan')
        if self._annotated:
            raise Stop('second_annotation_read', 'annotations are read once')
        self._annotated = True
        keep = set(final)
        return {k: {'selected': set(v['selected']), 'unresolved': v['unresolved']} for k, v in self._ann.items()
                if k in keep}


# ------------------------------------------------------------------------------------------------ real (never used here)
class _Discard(io.TextIOBase):
    """Sink for anything the native code prints (it can print scenario identifiers); nothing is kept."""

    def write(self, s):
        return len(s)


@contextlib.contextmanager
def _quiet():
    sink = _Discard()
    with contextlib.redirect_stdout(sink), contextlib.redirect_stderr(sink):
        yield


def _tfrecords(data):
    """TFRecord framing over in-memory bytes (uint64 length, uint32 masked CRC, payload, uint32 masked CRC)."""
    off, n = 0, len(data)
    while off < n:
        if off + 12 > n:
            raise Stop('annotation_record', 'truncated record header')
        (length,) = struct.unpack_from('<Q', data, off)
        off += 12
        if off + length + 4 > n:
            raise Stop('annotation_record', 'truncated record')
        yield data[off:off + length]
        off += length + 4


class RealProvider:
    """Real WOMD provider. Written for the later released read; never constructed in CL436 production runs (the
    supplement-03 rehearsal exercises it on WOMD training shards only).

    Construction binds verified metadata. Runtime module resolution, YAML loading and native setup occur only after
    the durable record. The entry owns the separate exact-path annotation existence check.
    Source per pre-native scenario: the authenticated converted scenario (ScenarioNet pickle) named by the verified
    release locator. Within the single open: authenticate the bytes, check the exact top-level ID and the SDC against
    the locator and the census row, read the 30 SDC validity bits (frames 21-50) independently of native
    preprocessing, and only for cached scenes with all 30 bits true obtain center_gt_trajs / center_gt_trajs_mask
    through the native path, verifying the centred target, mask, shape and finite xy; copy just 30 x 2.
    Annotations: the authenticated causal_labels.tfrecord bytes parsed once in RAM; union of every labeler's IDs;
    selected = parseable IDs whose trusted track count is exactly 1; unresolved = other parseable IDs plus the distinct
    malformed strings (cl196 parse_labels_stage0.py:37-47,64-71); final-roster scenarios only.
    """
    kind = 'real'

    def __init__(self, verified, cfg, run_dir):
        from .release import VerifiedRelease
        if not isinstance(verified, VerifiedRelease):
            raise ReleaseRefused('real provider without a verified release')
        if os.path.realpath(os.path.dirname(run_dir.rstrip(os.sep))) != verified.run_root:
            raise ReleaseRefused('real provider outside the released run root')
        self.verified, self.cfg, self.run_dir = verified, cfg, run_dir
        self._scanned = self._scan_done = self._annotated = False
        Boundary.real_constructed += 1

    def _prepare(self):
        """Load the runtime dependencies after the durable access record."""
        import sys
        from pathlib import Path
        real = self.cfg.get('real') or {}
        code, ur = real.get('stage0_code'), real.get('unitraj_root')
        if not isinstance(code, str) or not isinstance(ur, str):
            raise Stop('provider_setup', 'real.stage0_code / real.unitraj_root not configured')
        UR = Path(ur)
        need = [Path(code) / 'window_candidates_stage0_v2.py', UR / 'unitraj/configs/config.yaml',
                UR / 'unitraj/configs/method/autobot.yaml']
        if not all(p.is_file() for p in need):
            raise Stop('provider_setup', 'native code or configuration file absent')
        ann = self.verified._annotations or {}
        proto = Path(str(ann.get('proto_dir'))) / 'causal_labels_pb2.py'
        if not proto.is_file():
            raise Stop('provider_setup', 'annotation proto absent')
        try:
            with _quiet():
                sys.path.insert(0, code)
                import window_candidates_stage0_v2 as ST           # bound CL196 module (release manifest)
                if os.path.realpath(str(ST.UR)) != os.path.realpath(ur):
                    raise Stop('provider_setup', 'Stage0 module binds another UniTraj root')
                conf = ST.OmegaConf.load(UR / 'unitraj/configs/config.yaml')
                method = ST.OmegaConf.load(UR / 'unitraj/configs/method/autobot.yaml')
                conf.method = method
                conf = ST.OmegaConf.merge(conf, method)
                conf.only_train_on_ego = True
                conf.max_num_agents = 15
                conf.past_len = 21
                conf.future_len = 60
                conf.remove_outliers = False
                conf.load_data_workers = 1
                conf.debug = True
                ds = ST.Stage0Dataset(conf, is_validation=True)
                ds.starting_frame = 0
                sys.path.insert(0, str(proto.parent))
                from causal_labels_pb2 import CausalLabels
        except Stop:
            raise
        except Exception:
            raise Stop('provider_setup', 'native dataset or annotation proto could not be prepared')
        return ds, CausalLabels

    def scan(self, seed, prenative, *, purpose='single authorized evaluation read'):
        import pickle
        if self._scanned:
            raise Stop('second_scan', 'one source scan per seed')
        self._scanned = True
        locators = self.verified._locators
        consume_attempt(self.run_dir, seed, {'provider': 'real', 'release_sha256': self.verified.summary['release_sha256']},
                        purpose)
        self._dataset, self._labels_cls = self._prepare()
        for row in prenative:
            sid = row['scenario_id']
            loc = locators[sid]
            Boundary.real_lookups += 1
            with open(loc['path'], 'rb') as f:
                raw = f.read()
            if sha256_bytes(raw) != loc['sha256']:
                raise Stop('source_authentication', 'converted scenario digest mismatch')
            scene = pickle.loads(raw)
            del raw
            sdc = str(loc['sdc_id'])
            meta = scene.get('metadata') or {}
            # converter assertions (convert_shards_cl250.py:60-61): exact top-level ID and metadata SDC
            if scene.get('id') != sid or str(meta.get('sdc_id')) != sdc or sdc != str(row['sdc_id']) or \
                    sdc not in scene.get('tracks', {}):
                raise Stop('source_identity', 'source scenario or SDC differs from the locator and census')
            v = np.asarray(scene['tracks'][sdc]['state']['valid'])
            if v.ndim == 2 and v.shape[1] == 1:
                v = v[:, 0]
            if v.ndim != 1 or v.shape[0] < 51 or not np.isin(v[21:51], (0, 1)).all():
                raise Stop('source_shape', 'validity frames')
            valid = v[21:51].astype(bool).copy()
            gt = None
            if row.get('cached') and valid.all():
                with _quiet():
                    out = self._dataset.process(self._dataset.preprocess(scene))
                if len(out) != 1:
                    raise Stop('native_path', 'native output count')
                o = out[0]
                if str(o.get('center_objects_id')) != sdc or str(o.get('scenario_id', sid)) != sid:
                    raise Stop('native_path', 'centred target differs from the SDC')
                g = np.asarray(o['center_gt_trajs'])
                m = np.asarray(o['center_gt_trajs_mask'])
                if g.ndim != 2 or g.shape[0] < 30 or g.shape[1] < 2 or m.ndim != 1 or m.shape[0] < 30:
                    raise Stop('native_path', 'native target shape')
                if not np.array_equal(m[:30].astype(bool), valid):
                    raise Stop('mask_identity', 'native mask differs from source validity')
                gt = np.array(g[:30, :2], dtype=np.float64, copy=True)
                if not np.isfinite(gt).all():
                    raise Stop('native_path', 'native target not finite')
                del out, o, g, m
            del scene
            yield sid, valid, gt
        self._scan_done = True

    def annotations(self, final):
        if not self._scan_done:
            raise Stop('annotation_order', 'annotations only after this provider completed its scan')
        if self._annotated:
            raise Stop('second_annotation_read', 'annotations are read once')
        self._annotated = True
        Boundary.real_annotation_lookups += 1
        ann = self.verified._annotations                             # path, sha256, proto_dir, track_id_counts
        with open(ann['path'], 'rb') as f:
            data = f.read()                                          # one open: hash and parse the same bytes
        if sha256_bytes(data) != ann['sha256']:
            raise Stop('annotation_authentication', 'causal labels digest mismatch')
        keep = set(final)
        counts = ann['track_id_counts']                              # scenario_id -> {track_id: count} (trusted join)
        raw = {}
        for rec_bytes in _tfrecords(data):
            rec = self._labels_cls()
            rec.ParseFromString(rec_bytes)
            sid = rec.scenario_id
            if not sid:
                raise Stop('annotation_record', 'record without scenario_id')
            if sid not in keep:
                continue
            entry = raw.setdefault(sid, {'ids': set(), 'bad': set()})
            for lab in rec.labeler_results:
                for v in lab.causal_agent_ids:
                    if re.fullmatch(r'[0-9]+', v.strip()):
                        entry['ids'].add(str(int(v.strip())))
                    else:
                        entry['bad'].add(v)
        del data
        out = {}
        for sid, e in raw.items():
            if sid not in counts:
                raise Stop('annotation_join', 'trusted join map missing for an annotated final scenario')
            c = counts[sid]
            sel = {i for i in e['ids'] if c.get(i, 0) == 1}
            out[sid] = {'selected': sel, 'unresolved': len(e['ids']) - len(sel) + len(e['bad'])}
        return out
