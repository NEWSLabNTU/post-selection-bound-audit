"""N0 noise ledger for WOMD K31 (DenseTNT, NDPNet): N1, N1b, N2 and their zero-amplitude gates. Never reads labels.

One draw or action per model call, as in the main entry predict_ledger_133.py (68cce20c): noise addendum 01 item 2
ties positive N1/N1b batching to the formal ledger header, and the WOMD main ledgers run one item per call.

Perturbation (noise registration v1.0 section 1 items 1-3, addendum 01 item 3, A04 items 9-10):
  translate one object's valid history positions (frames 0..20, x and y only; ego never) by one plane vector of
  magnitude A and direction theta = 2*pi*u, u = Generator(PCG64(SeedSequence([20261117, exp, amp_index, window_index]))).random()
  exp: N1 = 1, N2 = 2, N1b = 3. amp_index: position of the stream amplitude in (0.1, 0.3, 1.0, 3.0) for N1/N1b and
  (0.01, 0.1) for N2. A zero-amplitude arm uses the stream of 0.1 m with magnitude zero (same arithmetic per draw).
  window_index: all windows of the table sorted by scenario_id UTF-8 bytes, from 0.
  Draw order: N1 slots 1..n ascending, draws 0..L-1 in each; N1b draw q = 0..n*L-1 takes n angles in slot order;
  N2 one angle per object, occupied slots ascending then outside candidates in table order.
  The stage is where each model's roster acts:
    DenseTNT: the Scenario's ObjectState center_x/center_y (double), changed in place and restored after the forward;
              the bridge (scenario_to_m2i.vector_input) reads them as for any roster.
    NDPNet:   rows of the target graph's agent.position (float32) after target_graph; valid frames by the raw
              ObjectState.valid; native_scene is built once per window and never changed.
  Arithmetic: source value to float64, add the float64 displacement, write back in the source dtype.

Usage: python -B n0_ledger_r6.py --model densetnt --seed 20261006 --checkpoint CKPT --inputs NATIVE --output OUT
           --arms main:0,N1:0,N2:0 [--windows FILE] [--rotate] [--device cuda:0] [--predictor model|marker] [--allow-any-checkpoint]
Each arm writes OUT/<arm>.sqlite (xy30 <f8 and scores <f8 per row, key unique per window); OUT/timing.jsonl holds
per-window, per-arm stage times.

r2 supersedes n0_ledger.py (dac5ce25) for positive-amplitude runs; r1 stays the entry of the armed zero-amplitude
first hour (coordinator 12-08: the first hour is not changed). Added in r2, nothing else changed:
  Landed displacement (coordinator 12-08 item 2): for every draw, per moved object and frame, the displacement the
  model input actually carries, as float64(written back, in the model's input dtype) - float64(original, same dtype):
    DenseTNT: float32(center_x after) - float32(center_x before), the cast scenario_to_m2i.vector_input makes (line 59);
    NDPNet:   agent.position after - before (float32 rows of the graph, or of the N2 copy of the record).
  Stored in table landed(window_id, key, objects <i8 [m], dxy <f4 [m, 21, 2]) of the arm's SQLite file; NaN where a
  frame was not moved (raw ObjectState.valid false). N1/N1b: one row per draw, key = the draw key, objects in plan
  order. N2: one row per window, key 'N2:window', objects in plan order (occupied slots, then outside candidates).
  Positive amplitudes only; at zero amplitude every moved frame is asserted to land exactly 0 and nothing is stored.
  Each value is asserted exact in float32 and the subtraction exact in float64 (a + d == b).
  timing.jsonl gains 'landed' (computing the record) and 'landed_insert' (its INSERT) per window and arm.

r3 supersedes n0_ledger_r2.py (458d3548): each arm's SQLite file is created with PRAGMA page_size=65536 (asserted).
At the default 4096 the WITHOUT ROWID rows overflow their pages: stand-in standin_03 stored 4,675 B per main row and
13,429 B per N1b row; at 65536 a synthetic probe of the same layout stores 3,287 and 9,840 B
(outputs/PAGE_SIZE_PROBE_20261208.txt). Row content, keys and every other line are unchanged.

r4 supersedes n0_ledger_r3.py (05657435), coordinator 12-13 11:27. Three changes, nothing else:
  1. DenseTNT seed 20261008 is accepted: its training-order digest 9e516fca (completion receipt) joins the table.
  2. N2 leaves out the order control O (contract r3 T2: "with N2 without O"); the window's displacements are drawn
     as before, the remaining actions keep their order, and the gate V arm N2:0 is the same list.
  3. New arm S0:0, one forward per window: the S0 item of the main arm, through the same make_input and predict;
     file S0_0.sqlite, key S0, no displacement and no landed table.

r6 supersedes n0_ledger_r4.py (b0364fad) for the gate V arm N2:0 where the disk does not hold a second copy of the ledger. One change:
  option --equal-to MAIN.sqlite (arm N2:0 alone): the main-ledger file of the same model, seed, weight and windows, written on the
  same host. A row whose top_index, xy30 and scores are byte for byte the main row's is counted, not stored; any other row goes to
  table rows as in r4. Table equal(window_id, rows, sha256): number of equal rows and the digest of key, top_index, xy30, scores of
  those rows as THIS run computed them, production order, so that the claim can be checked against the main file afterwards.
"""
import argparse, gzip, hashlib, io, json, math, os, sqlite3, sys, time
from pathlib import Path
import numpy as np
import torch

ENTRY = Path(os.environ.get('N0_MAIN_ENTRY', '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry'))
SOURCES = Path(os.environ.get('N0_SOURCES', '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/sources'))
sys.path.insert(0, str(ENTRY))
from shared_actions import actions  # noqa: E402  (36419fc0, the action code of the main ledgers)
from registered_pool import eligible_ids  # noqa: E402

WINDOWS_SHA = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
DELTAS = (0.1, 0.3, 1.0, 3.0)
EPSILONS = (0.01, 0.1)
EXPERIMENT = {'N1': 1, 'N2': 2, 'N1b': 3}
UNPERTURBED = ('main', 'S0')
HISTORY = 21


def sha(p):
    h = hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda: f.read(8 * 1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()


def window_indices(rows):
    order = sorted({r['scenario_id'] for r in rows}, key=lambda s: s.encode('utf-8'))
    assert len(order) == len(rows) == 5858
    return {s: i for i, s in enumerate(order)}


def stream(product, amplitude, window_index):
    stream_amp = amplitude if amplitude != 0 else 0.1
    levels = EPSILONS if product == 'N2' else DELTAS
    amp_index = levels.index(stream_amp)
    return np.random.Generator(np.random.PCG64(np.random.SeedSequence([20261117, EXPERIMENT[product], amp_index, window_index])))


def displacement(rng, amplitude):
    theta = 2 * np.pi * rng.random()
    return (amplitude * np.cos(theta), amplitude * np.sin(theta))


def landed_rows(pairs):
    """pairs: list of (actor, frames, before, after) with before/after float32 arrays [len(frames), 2].
    Returns (objects <i8 [m], dxy <f4 [m, HISTORY, 2]) with NaN where a frame was not moved."""
    objects = np.asarray([a for a, _, _, _ in pairs], dtype='<i8')
    dxy = np.full((len(pairs), HISTORY, 2), np.nan, dtype='<f8')
    for m, (_, frames, before, after) in enumerate(pairs):
        b = np.asarray(before, dtype=np.float32).astype(np.float64)
        a = np.asarray(after, dtype=np.float32).astype(np.float64)
        d = a - b
        assert np.array_equal(b + d, a), 'landed displacement not exact in float64'
        dxy[m, frames] = d
    out = dxy.astype('<f4')
    assert np.array_equal(out.astype(np.float64), dxy, equal_nan=True), 'landed displacement not exact in float32'
    return objects, out


def plan(row, product, amplitude, window_index):
    """Return (window_offsets, items); items are (key, roster, outgoing, incoming, offsets) in production order."""
    base, outside = row['roster'], row['outside']
    n, L = len(base) - 1, len(outside)
    if product == 'main':
        return {}, [(k, r, o, i, {}) for k, r, o, i in actions(row)]
    if product == 'S0':
        return {}, [(k, r, o, i, {}) for k, r, o, i in actions(row) if k == 'S0']
    rng = stream(product, amplitude, window_index)
    if product == 'N2':
        offsets = {}
        for actor in base[1:] + outside:
            offsets[actor] = displacement(rng, amplitude)
        return offsets, [(k, r, o, i, {}) for k, r, o, i in actions(row) if not k.startswith('O:')]
    items = []
    if product == 'N1':
        for o in range(1, n + 1):
            for q in range(L):
                items.append((f'N1:{o}:{q}', base, None, None, {base[o]: displacement(rng, amplitude)}))
    elif product == 'N1b':
        for q in range(n * L):
            items.append((f'N1b:{q}', base, None, None, {base[o]: displacement(rng, amplitude) for o in range(1, n + 1)}))
    else:
        raise ValueError(product)
    return {}, items


class Dense:
    """DenseTNT path: identical per-action work to predict_ledger_133.py lines 76 and 89-106."""

    def __init__(self, args, output):
        sys.path[:0] = [str(SOURCES / 'densetnt/formal')]
        from womd_dense import model_args, VectorNet
        import scenario_to_m2i as bridge
        from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
        pool = descriptor_pool.DescriptorPool()
        for d in descriptor_pb2.FileDescriptorSet.FromString((ENTRY / 'scenario_descriptor_set.pb').read_bytes()).file:
            pool.Add(d)
        self.cls = message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
        state_desc = pool.FindMessageTypeByName('waymo.open_dataset.ObjectState')
        assert state_desc.fields_by_name['center_x'].type == state_desc.fields_by_name['center_x'].TYPE_DOUBLE
        assert state_desc.fields_by_name['center_y'].type == state_desc.fields_by_name['center_y'].TYPE_DOUBLE
        self.bridge = bridge
        self.dargs = model_args(output)
        self.dargs.do_train = False
        self.dargs.do_eval = True
        self.VectorNet = VectorNet

    def load(self, state, args):
        model = self.VectorNet(self.dargs)
        model.load_state_dict(state['model'], strict=True)
        if not args.allow_any_checkpoint:
            expected_order = {20261006: '0ac5dd553f093291dc618f186bba06f6e3b7b1b9e0f6a9992a285342bead653d',
                              20261007: '2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611',
                              20261008: '9e516fca6f479349c235a7141ced33317e56c34e97a0074e682771620e6ca34d'}
            assert args.checkpoint.name == 'last.pt' and state['epoch'] == 30 and state['run'] == dict(
                seed=args.seed, order_sha256=expected_order[args.seed], members=387903, batch_size=16, updates_per_epoch=24244)
        return model

    def window(self, raw, row):
        scene = self.cls.FromString(raw)
        return dict(scene=scene, tracks={t.id: t for t in scene.tracks}, worldmap=self.bridge.roadgraph(scene))

    def digest(self, ctx):
        h = hashlib.sha256()
        for t in ctx['scene'].tracks:
            for s in t.states[:HISTORY]:
                h.update(np.float64(s.center_x).tobytes() + np.float64(s.center_y).tobytes())
        return h.hexdigest()

    def apply(self, ctx, offsets):
        saved = []
        for actor, (dx, dy) in offsets.items():
            for j, s in enumerate(ctx['tracks'][actor].states[:HISTORY]):
                if s.valid:
                    saved.append((actor, j, s, s.center_x, s.center_y))
                    s.center_x = float(np.float64(s.center_x) + np.float64(dx))
                    s.center_y = float(np.float64(s.center_y) + np.float64(dy))
        return saved

    def restore(self, ctx, saved):
        for _, _, s, x, y in reversed(saved):
            s.center_x = x
            s.center_y = y

    def landed(self, offsets, saved):
        """Per moved object: float32(after) - float32(before) at its moved frames, as vector_input casts them."""
        by_actor = {actor: ([], [], []) for actor in offsets}
        for actor, j, s, x, y in saved:
            f, b, a = by_actor[actor]
            f.append(j); b.append((x, y)); a.append((s.center_x, s.center_y))
        return landed_rows([(actor, np.asarray(f, dtype=np.int64), np.asarray(b, dtype=np.float64).reshape(-1, 2).astype(np.float32),
                             np.asarray(a, dtype=np.float64).reshape(-1, 2).astype(np.float32)) for actor, (f, b, a) in by_actor.items()])

    def make_input(self, ctx, roster, offsets, capture=None, record=None):
        """Forward input for one roster; offsets are applied around the bridge call and restored.
        record (dict) receives 'landed' = landed_rows(...) and its compute time when offsets are given."""
        bridge, scene = self.bridge, ctx['scene']
        saved = self.apply(ctx, offsets)
        try:
            if record is not None and offsets:
                tl = time.perf_counter()
                record['landed'] = self.landed(offsets, saved)
                record['seconds'] = time.perf_counter() - tl
            original = bridge.utils_cython.get_agents
            cap = {}

            def capture_agents(states, valid, types, *rest, **kwargs):
                cap.update(states=states.copy(), valid=valid.copy(), types=types.copy())
                result = original(states, valid, types, *rest, **kwargs)
                cap['spans'] = result[1].copy()
                return result
            bridge.utils_cython.get_agents = capture_agents
            try:
                item = bridge.vector_input(scene, roster, 20, 60, self.dargs, False, ctx['worldmap'])
            finally:
                bridge.utils_cython.get_agents = original
            tracks = ctx['tracks']
            expected = np.asarray([[(v.center_x, v.center_y, v.length, v.width, v.heading, v.velocity_x, v.velocity_y)
                                    for v in tracks[i].states[:21]] for i in roster], np.float32)
            expected[:, :, :2] = bridge.utils_cython.get_normalized(expected[:, :, :2], item['normalizer'])
            assert np.array_equal(cap['states'], expected)
            assert np.array_equal(cap['valid'], [[v.valid for v in tracks[i].states[:21]] for i in roster])
            assert cap['types'].tolist() == [tracks[i].object_type for i in roster]
            assert cap['spans'].tolist() == [[20 * i, 20 * (i + 1)] for i in range(len(roster))]
            assert item['map_start_polyline_idx'] == len(roster)
            if capture is not None:
                capture.update(cap)
        finally:
            self.restore(ctx, saved)
        return item

    def predict(self, model, item, device):
        result = model([item], torch.device(device))
        return np.asarray(result[0][0]), np.asarray(result[1][0])


class Ndp:
    """NDPNet path: identical per-action work to predict_ledger_133.py lines 69-87, plus the graph translation."""

    def __init__(self, args, output):
        sys.path[:0] = [str(SOURCES / 'deps'), str(SOURCES / 'ndpnet/formal')]
        from womd_data import native_scene, target_graph, SingleSceneFeatures, load_scenario
        from train_womd import build_model, center_prediction
        from torch_geometric.data import Batch
        self.native_scene, self.target_graph = native_scene, target_graph
        self.SingleSceneFeatures, self.load_scenario = SingleSceneFeatures, load_scenario
        self.build_model, self.center_prediction, self.Batch = build_model, center_prediction, Batch
        self.features = None
        self.output = output
        self.schema = (ENTRY / 'scenario_descriptor_set.pb').read_bytes()

    def load(self, state, args):
        model = self.build_model()
        model.load_state_dict(state['state_dict'], strict=True)
        if not args.allow_any_checkpoint:
            cfg = json.loads((args.checkpoint.parent / 'training_config.json').read_text())
            assert args.checkpoint.name == 'epoch32.ckpt' and state['epoch'] == 32 and cfg['seed'] == args.seed and cfg['members'] == 387903
            assert state['global_step'] == math.ceil(cfg['members'] / (cfg['batch_size'] * cfg['accumulate'])) * 32
        return model

    def window(self, raw, row):
        scene = self.load_scenario(raw, self.schema)
        if self.features is None:
            self.features = self.SingleSceneFeatures(str(self.output / 'feature_runtime'), split='test', num_historical_steps=21, num_future_steps=60)
        record = self.native_scene(scene, self.features, [row['sdc_id']])
        pool = eligible_ids(scene)
        accepted = row['roster'] + row['outside']
        assert len(accepted) == len(set(accepted)) and set(pool) == set(accepted)
        assert set(record['ranks'][row['sdc_id']]) == set(accepted)
        valid_raw = {t.id: np.asarray([s.valid for s in t.states[:HISTORY]], bool) for t in scene.tracks}
        return dict(scene=scene, record=record, valid_raw=valid_raw, sdc=row['sdc_id'], base_record=record)

    def digest(self, ctx):
        return hashlib.sha256(ctx['base_record']['agent']['position'].numpy().tobytes()).hexdigest()

    def translate_rows(self, position, ids, offsets, valid_raw, pairs=None):
        pos = position.numpy()
        for actor, (dx, dy) in offsets.items():
            k = ids.index(actor)
            frames = np.flatnonzero(valid_raw[actor][:HISTORY])
            before = pos[k, frames, :2].copy() if pairs is not None else None
            pos[k, frames, 0] = (pos[k, frames, 0].astype(np.float64) + np.float64(dx)).astype(np.float32)
            pos[k, frames, 1] = (pos[k, frames, 1].astype(np.float64) + np.float64(dy)).astype(np.float32)
            if pairs is not None:
                pairs.append((actor, frames, before, pos[k, frames, :2].copy()))

    def apply(self, ctx, offsets, record=None):
        """Window-level offsets (N2): a translated copy of the record's positions; the base record is untouched.
        record (dict) receives 'landed' and its compute time."""
        if not offsets:
            return None
        src = ctx['base_record']
        agent = dict(src['agent'])
        agent['position'] = src['agent']['position'].clone()
        pairs = [] if record is not None else None
        self.translate_rows(agent['position'], agent['id'].tolist(), offsets, ctx['valid_raw'], pairs)
        if record is not None:
            tl = time.perf_counter()
            record['landed'] = landed_rows(pairs)
            record['seconds'] = time.perf_counter() - tl
        ctx['record'] = dict(src, agent=agent)
        return True

    def restore(self, ctx, saved):
        ctx['record'] = ctx['base_record']

    def make_input(self, ctx, roster, offsets, capture=None, record=None):
        graph = self.target_graph(ctx['record'], ctx['sdc'], roster, training=False)
        if offsets:
            pairs = [] if record is not None else None
            self.translate_rows(graph['agent'].position, graph['agent'].id.tolist(), offsets, ctx['valid_raw'], pairs)
            if record is not None:
                tl = time.perf_counter()
                record['landed'] = landed_rows(pairs)
                record['seconds'] = time.perf_counter() - tl
        if capture is not None:
            capture['graph'] = graph
        return graph

    def predict(self, model, graph, device, row):
        batch = self.Batch.from_data_list([graph]).to(device)
        consumed = batch['agent'].id.tolist()
        modes, scores, _ = self.center_prediction(model, batch)
        local = modes[0, :, :, :2].cpu().numpy().astype(np.float64)
        scores = scores[0].cpu().numpy()
        x, y, h = row['pose']
        c, s = math.cos(h), math.sin(h)
        return local @ np.array([[c, s], [-s, c]]) + np.array([x, y]), scores, consumed


def marker_of(window_id, key):
    return int(hashlib.sha256(f'{window_id}|{key}'.encode()).hexdigest()[:8], 16)


def marker_output(window_id, key):
    """Stand-in forward for check K: values fixed by (window_id, key); mode, step and axis distinguishable; all exact in f8."""
    m = marker_of(window_id, key)
    xy = np.full((6, 60, 2), float(m))
    xy += np.arange(6)[:, None, None] * 0.25 + np.arange(60)[None, :, None] * 2.0 ** -10
    xy[:, :, 1] += 0.5
    scores = ((np.arange(6) + m) % 6).astype(np.float64)
    return xy, scores


def parse_arms(text):
    arms = []
    for part in text.split(','):
        product, amp = part.split(':')
        amp = float(amp)
        assert product in ('main', 'S0', 'N1', 'N1b', 'N2') and (product not in UNPERTURBED or amp == 0)
        if amp != 0:
            assert amp in (EPSILONS if product == 'N2' else DELTAS)
        arms.append((product, amp))
    assert len(set(arms)) == len(arms)
    return arms


def arm_name(product, amp):
    return f'{product}_{amp:g}'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', choices=['ndpnet', 'densetnt'], required=True)
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--checkpoint', type=Path)
    ap.add_argument('--inputs', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--arms', required=True)
    ap.add_argument('--windows', type=Path)
    ap.add_argument('--rotate', action='store_true')
    ap.add_argument('--device', default='cpu')
    ap.add_argument('--predictor', choices=['model', 'marker'], default='model')
    ap.add_argument('--allow-any-checkpoint', action='store_true')
    ap.add_argument('--equal-to', type=Path)
    args = ap.parse_args()
    arms = parse_arms(args.arms)
    assert args.equal_to is None or arms == [('N2', 0.0)], '--equal-to is for the arm N2:0 alone'
    assert sha(args.inputs / 'windows.jsonl') == WINDOWS_SHA
    torch.set_num_threads(1); torch.manual_seed(args.seed); np.random.seed(args.seed)
    args.output.mkdir(parents=True, exist_ok=False)
    path = Dense(args, args.output) if args.model == 'densetnt' else Ndp(args, args.output)
    checkpoint_hash, model = None, None
    if args.predictor == 'model':
        data = args.checkpoint.read_bytes()
        checkpoint_hash = hashlib.sha256(data).hexdigest()
        state = torch.load(io.BytesIO(data), map_location='cpu', weights_only=False)
        del data
        model = path.load(state, args)
        model.to(args.device).eval()
        del state
    rows = [json.loads(x) for x in (args.inputs / 'windows.jsonl').read_text().splitlines()]
    index = window_indices(rows)
    if args.windows:
        wanted = [x.strip() for x in args.windows.read_text().splitlines() if x.strip()]
        by_id = {r['window_id']: r for r in rows}
        rows = [by_id[w] for w in wanted]
    dbs = {}
    main = None
    if args.equal_to:
        main = sqlite3.connect(f'file:{args.equal_to.resolve().as_posix()}?mode=ro', uri=True)
        mm = {k: json.loads(v) for k, v in main.execute('SELECT key, value FROM metadata')}
        assert (mm['model'], mm['seed'], mm['checkpoint_sha256'], mm['product'], mm['amplitude'], mm['predictor']) == (args.model, args.seed, checkpoint_hash, 'main', 0.0, args.predictor), 'the main file is of another model, seed or weight'
    for product, amp in arms:
        db = sqlite3.connect(args.output / f'{arm_name(product, amp)}.sqlite')
        db.execute('PRAGMA page_size=65536')
        db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
        assert db.execute('PRAGMA page_size').fetchone()[0] == 65536
        db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        if product not in UNPERTURBED:
            db.execute('CREATE TABLE landed (window_id TEXT,key TEXT,objects BLOB,dxy BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        meta = dict(model=args.model, seed=args.seed, checkpoint=str(args.checkpoint), checkpoint_sha256=checkpoint_hash,
                    predictor=args.predictor, product=product, amplitude=amp, stream_amplitude=(amp if amp else 0.1),
                    frame='WOMD world xy metres', xy_dtype='<f8', xy_shape=[6, 30, 2], scores_dtype='<f8',
                    mode_order='native unchanged; zero-based; top_index=argmax(scores)', batch='one item per model call',
                    action_table_sha256=WINDOWS_SHA, n0_sha256=sha(__file__), action_code_sha256=sha(ENTRY / 'shared_actions.py'),
                    sqlite_page_size=65536,
                    landed=(f'none ({product} arm)' if product in UNPERTURBED else
                            'table landed: objects <i8 [m], dxy <f4 [m,21,2] = float64(after) - float64(before) in the model input dtype; '
                            'NaN where not moved; N1/N1b one row per draw key, N2 one row per window key N2:window; '
                            'positive amplitudes only (zero amplitude asserted 0, not stored)'))
        if product == 'N2':
            meta['excluded_actions'] = 'O'
        if main is not None:
            db.execute('CREATE TABLE equal (window_id TEXT PRIMARY KEY,rows INTEGER,sha256 TEXT) WITHOUT ROWID')
            meta['equal_to'] = dict(file=str(args.equal_to), entry=mm['n0_sha256'], bytes=args.equal_to.stat().st_size)
        db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in meta.items()])
        db.commit()
        dbs[(product, amp)] = db
    timing = (args.output / 'timing.jsonl').open('x')
    counts = {a: 0 for a in arms}
    landed_counts = {a: 0 for a in arms}

    def store_landed(db, product, amp, window_id, key, landed):
        objects, dxy = landed
        if amp == 0:
            moved = dxy[np.isfinite(dxy)]
            assert moved.size == 0 or not moved.any(), 'zero amplitude moved a coordinate'
            return 0.0
        tl = time.perf_counter()
        db.execute('INSERT INTO landed VALUES (?,?,?,?)', (window_id, key, objects.tobytes(), dxy.tobytes()))
        landed_counts[(product, amp)] += 1
        return time.perf_counter() - tl
    with torch.inference_mode():
        for wn, row in enumerate(rows):
            t0 = time.perf_counter()
            raw = gzip.decompress((args.inputs / row['payload']).read_bytes())
            assert hashlib.sha256(raw).hexdigest() == row['payload_sha256']
            ctx = path.window(raw, row)
            start_digest = path.digest(ctx)
            setup = time.perf_counter() - t0
            order = arms[wn % len(arms):] + arms[:wn % len(arms)] if args.rotate else arms
            for product, amp in order:
                db = dbs[(product, amp)]
                st = dict(apply=0.0, input=0.0, model=0.0, insert=0.0, landed=0.0, landed_insert=0.0)
                ta = time.perf_counter()
                window_offsets, items = plan(row, product, amp, index[row['scenario_id']])
                base = {k: (t, x, s) for k, t, x, s in main.execute('SELECT key, top_index, xy30, scores FROM rows WHERE window_id=?', (row['window_id'],))} if main is not None else {}
                same_n, same_h = 0, hashlib.sha256()
                wrec = {}
                saved = None
                try:
                    if window_offsets:
                        if args.model == 'densetnt':
                            saved = path.apply(ctx, window_offsets)
                            tl = time.perf_counter()
                            wrec['landed'] = path.landed(window_offsets, saved)
                            wrec['seconds'] = time.perf_counter() - tl
                        else:
                            saved = path.apply(ctx, window_offsets, wrec)
                        st['landed'] += wrec['seconds']
                        st['landed_insert'] += store_landed(db, product, amp, row['window_id'], 'N2:window', wrec['landed'])
                    st['apply'] += time.perf_counter() - ta - st['landed'] - st['landed_insert']
                    for key, roster, outgoing, incoming, offsets in items:
                        rec = {}
                        t1 = time.perf_counter()
                        item = path.make_input(ctx, roster, offsets, record=rec if offsets else None)
                        t2 = time.perf_counter()
                        if offsets:
                            st['landed'] += rec['seconds']
                            t2 -= rec['seconds']
                        if args.predictor == 'marker':
                            xy, scores = marker_output(row['window_id'], key)
                        elif args.model == 'densetnt':
                            xy, scores = path.predict(model, item, args.device)
                        else:
                            xy, scores, consumed = path.predict(model, item, args.device, row)
                            if list(consumed) != list(roster):
                                raise ValueError('Consumed ordered physical IDs differ')
                        t3 = time.perf_counter()
                        assert xy.shape == (6, 60, 2) and scores.shape == (6,) and np.isfinite(xy).all() and np.isfinite(scores).all()
                        top = int(scores.argmax())
                        xy30 = np.ascontiguousarray(np.asarray(xy, dtype='<f8')[:, :30, :])
                        made = (top, xy30.tobytes(), np.asarray(scores, dtype='<f8').tobytes())
                        if base.get(key) == made:
                            same_n += 1; same_h.update(f'{key}|{top}|'.encode()); same_h.update(made[1]); same_h.update(made[2])
                        else:
                            db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (row['window_id'], key) + made)
                        t4 = time.perf_counter()
                        if offsets:
                            st['landed_insert'] += store_landed(db, product, amp, row['window_id'], key, rec['landed'])
                        st['input'] += t2 - t1; st['model'] += t3 - t2 - (rec['seconds'] if offsets else 0.0); st['insert'] += t4 - t3
                        counts[(product, amp)] += 1
                finally:
                    if saved is not None:
                        path.restore(ctx, saved)
                tc = time.perf_counter()
                if main is not None:
                    db.execute('INSERT INTO equal VALUES (?,?,?)', (row['window_id'], same_n, same_h.hexdigest()))
                db.commit()
                st['commit'] = time.perf_counter() - tc
                st['wall'] = time.perf_counter() - ta
                timing.write(json.dumps(dict(window_id=row['window_id'], position=wn, arm=arm_name(product, amp), forwards=len(items), **st)) + '\n')
            end_digest = path.digest(ctx)
            assert end_digest == start_digest, 'window inputs changed in place'
            timing.write(json.dumps(dict(window_id=row['window_id'], position=wn, arm='window_setup', setup=setup, digest=start_digest,
                                         time=time.time())) + '\n')
            timing.flush()
    timing.close()
    summary = {}
    for (product, amp), db in dbs.items():
        actual = db.execute('SELECT COUNT(*) FROM rows').fetchone()[0]
        equal_n = db.execute('SELECT COALESCE(SUM(rows), 0) FROM equal').fetchone()[0] if main is not None else 0
        assert actual + equal_n == counts[(product, amp)]
        landed_rows_n = db.execute('SELECT COUNT(*) FROM landed').fetchone()[0] if product not in UNPERTURBED else 0
        assert landed_rows_n == landed_counts[(product, amp)]
        db.close()
        p = args.output / f'{arm_name(product, amp)}.sqlite'
        summary[arm_name(product, amp)] = dict(rows=actual, landed_rows=landed_rows_n, sqlite_bytes=p.stat().st_size, sha256=sha(p), **(dict(equal_rows=equal_n) if main is not None else {}))
    (args.output / 'receipt.json').write_text(json.dumps(dict(model=args.model, seed=args.seed, predictor=args.predictor,
                                                              windows=len(rows), arms=summary, n0_sha256=sha(__file__)), indent=2))
    print('N0_RESULT', json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
