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

Usage: python -B n0_ledger.py --model densetnt --seed 20261006 --checkpoint CKPT --inputs NATIVE --output OUT
           --arms main:0,N1:0,N2:0 [--windows FILE] [--rotate] [--device cuda:0] [--predictor model|marker] [--allow-any-checkpoint]
Each arm writes OUT/<arm>.sqlite (xy30 <f8 and scores <f8 per row, key unique per window); OUT/timing.jsonl holds
per-window, per-arm stage times.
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


def plan(row, product, amplitude, window_index):
    """Return (window_offsets, items); items are (key, roster, outgoing, incoming, offsets) in production order."""
    base, outside = row['roster'], row['outside']
    n, L = len(base) - 1, len(outside)
    if product == 'main':
        return {}, [(k, r, o, i, {}) for k, r, o, i in actions(row)]
    rng = stream(product, amplitude, window_index)
    if product == 'N2':
        offsets = {}
        for actor in base[1:] + outside:
            offsets[actor] = displacement(rng, amplitude)
        return offsets, [(k, r, o, i, {}) for k, r, o, i in actions(row)]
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
                              20261007: '2aaba10e6c563ce7fbffa5faf46c7e20958ba2384c03d7ce9c3c77813dafc611'}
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
            for s in ctx['tracks'][actor].states[:HISTORY]:
                if s.valid:
                    saved.append((s, s.center_x, s.center_y))
                    s.center_x = float(np.float64(s.center_x) + np.float64(dx))
                    s.center_y = float(np.float64(s.center_y) + np.float64(dy))
        return saved

    def restore(self, ctx, saved):
        for s, x, y in reversed(saved):
            s.center_x = x
            s.center_y = y

    def make_input(self, ctx, roster, offsets, capture=None):
        """Forward input for one roster; offsets are applied around the bridge call and restored."""
        bridge, scene = self.bridge, ctx['scene']
        saved = self.apply(ctx, offsets)
        try:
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

    def translate_rows(self, position, ids, offsets, valid_raw):
        pos = position.numpy()
        for actor, (dx, dy) in offsets.items():
            k = ids.index(actor)
            frames = np.flatnonzero(valid_raw[actor][:HISTORY])
            pos[k, frames, 0] = (pos[k, frames, 0].astype(np.float64) + np.float64(dx)).astype(np.float32)
            pos[k, frames, 1] = (pos[k, frames, 1].astype(np.float64) + np.float64(dy)).astype(np.float32)

    def apply(self, ctx, offsets):
        """Window-level offsets (N2): a translated copy of the record's positions; the base record is untouched."""
        if not offsets:
            return None
        src = ctx['base_record']
        agent = dict(src['agent'])
        agent['position'] = src['agent']['position'].clone()
        self.translate_rows(agent['position'], agent['id'].tolist(), offsets, ctx['valid_raw'])
        ctx['record'] = dict(src, agent=agent)
        return True

    def restore(self, ctx, saved):
        ctx['record'] = ctx['base_record']

    def make_input(self, ctx, roster, offsets, capture=None):
        graph = self.target_graph(ctx['record'], ctx['sdc'], roster, training=False)
        if offsets:
            self.translate_rows(graph['agent'].position, graph['agent'].id.tolist(), offsets, ctx['valid_raw'])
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
        assert product in ('main', 'N1', 'N1b', 'N2') and (product != 'main' or amp == 0)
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
    args = ap.parse_args()
    arms = parse_arms(args.arms)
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
    for product, amp in arms:
        db = sqlite3.connect(args.output / f'{arm_name(product, amp)}.sqlite')
        db.execute('CREATE TABLE metadata (key TEXT PRIMARY KEY,value TEXT)')
        db.execute('CREATE TABLE rows (window_id TEXT,key TEXT,top_index INTEGER,xy30 BLOB,scores BLOB,PRIMARY KEY(window_id,key)) WITHOUT ROWID')
        meta = dict(model=args.model, seed=args.seed, checkpoint=str(args.checkpoint), checkpoint_sha256=checkpoint_hash,
                    predictor=args.predictor, product=product, amplitude=amp, stream_amplitude=(amp if amp else 0.1),
                    frame='WOMD world xy metres', xy_dtype='<f8', xy_shape=[6, 30, 2], scores_dtype='<f8',
                    mode_order='native unchanged; zero-based; top_index=argmax(scores)', batch='one item per model call',
                    action_table_sha256=WINDOWS_SHA, n0_sha256=sha(__file__), action_code_sha256=sha(ENTRY / 'shared_actions.py'))
        db.executemany('INSERT INTO metadata VALUES (?,?)', [(k, json.dumps(v)) for k, v in meta.items()])
        db.commit()
        dbs[(product, amp)] = db
    timing = (args.output / 'timing.jsonl').open('x')
    counts = {a: 0 for a in arms}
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
                st = dict(apply=0.0, input=0.0, model=0.0, insert=0.0)
                ta = time.perf_counter()
                window_offsets, items = plan(row, product, amp, index[row['scenario_id']])
                saved = path.apply(ctx, window_offsets) if window_offsets else None
                st['apply'] += time.perf_counter() - ta
                try:
                    for key, roster, outgoing, incoming, offsets in items:
                        t1 = time.perf_counter()
                        item = path.make_input(ctx, roster, offsets)
                        t2 = time.perf_counter()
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
                        db.execute('INSERT INTO rows VALUES (?,?,?,?,?)', (row['window_id'], key, top, xy30.tobytes(), np.asarray(scores, dtype='<f8').tobytes()))
                        t4 = time.perf_counter()
                        st['input'] += t2 - t1; st['model'] += t3 - t2; st['insert'] += t4 - t3
                        counts[(product, amp)] += 1
                finally:
                    if saved is not None:
                        path.restore(ctx, saved)
                tc = time.perf_counter()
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
        assert actual == counts[(product, amp)]
        db.close()
        p = args.output / f'{arm_name(product, amp)}.sqlite'
        summary[arm_name(product, amp)] = dict(rows=actual, sqlite_bytes=p.stat().st_size, sha256=sha(p))
    (args.output / 'receipt.json').write_text(json.dumps(dict(model=args.model, seed=args.seed, predictor=args.predictor,
                                                              windows=len(rows), arms=summary, n0_sha256=sha(__file__)), indent=2))
    print('N0_RESULT', json.dumps(summary), flush=True)


if __name__ == '__main__':
    main()
