"""CL1148: predictions of one model for the ego records, all three seeds. One record per model call, float64 world metres, six modes, native scores, as in the formal ledgers.
Usage: python -B forward_train.py <densetnt|ndpnet> <cpu|cuda:0> <root> [root ...]    (or: all)
Per root and seed one file <OUT>/pred/<model>/<seed>/<root>.npz (read-only) and its receipt. Finished roots are skipped after their digest is checked, so a broken run goes on where it stopped.
Prints counts, seconds and digests. Reads no evaluation data."""
import hashlib, io, json, math, sqlite3, sys, time, zlib
from pathlib import Path

import numpy as np
import torch

import ctrain_lib as L


class Dense:
    def __init__(self):
        import dense_input as D
        self.D = D

    def load(self, data, seed):
        state = torch.load(io.BytesIO(data), map_location='cpu', weights_only=False); run = state['run']
        if state['epoch'] != 30 or run != dict(seed=seed, order_sha256=L.COHORT_SHA[f'order_{seed}.jsonl'], members=L.MEMBERS, batch_size=16, updates_per_epoch=24244):
            L.stop(6, 'the weight file is not the final epoch of this seed')
        m = self.D.VectorNet(self.D.args(L.HOME / 'tmp/model_log')); m.load_state_dict(state['model'], strict=True); return m

    def open(self, root):
        self.con = sqlite3.connect(L.data_path(L.PACKS / f'{root}.sqlite').as_uri() + '?mode=ro&immutable=1', uri=True)
        import pickle
        self.goals = pickle.loads(self.con.execute('SELECT goals FROM metadata').fetchone()[0])

    def item(self, scene, sdc):
        return self.D.assert_no_future(self.D.inference_item(self.D.read_item(self.con, scene, sdc), self.goals))

    def predict(self, model, item, pose, device):
        r = model([item], torch.device(device)); return np.asarray(r[0][0]), np.asarray(r[1][0])


class Ndp:
    def __init__(self):
        sys.path[:0] = [str(L.NDP / 'deps'), str(L.NDP / 'ndpnet/formal')]
        from womd_data import target_graph
        from train_womd import build_model, center_prediction
        from torch_geometric.data import Batch
        self.target_graph, self.build_model, self.center_prediction, self.Batch = target_graph, build_model, center_prediction, Batch

    def load(self, data, seed):
        state = torch.load(io.BytesIO(data), map_location='cpu', weights_only=False); cfg = json.loads((L.WEIGHTS[('ndpnet', seed)][0].parent / 'training_config.json').read_text())
        if state['epoch'] != 32 or cfg['seed'] != seed or cfg['members'] != L.MEMBERS or cfg['order_sha256'] != L.COHORT_SHA[f'order_{seed}.jsonl'] or state['global_step'] != math.ceil(cfg['members'] / (cfg['batch_size'] * cfg['accumulate'])) * 32:
            L.stop(6, 'the weight file is not the final epoch of this seed')
        m = self.build_model(); m.load_state_dict(state['state_dict'], strict=True); return m

    def open(self, root):
        self.con = sqlite3.connect(L.data_path(L.STORE / f'{root}.sqlite').as_uri() + '?mode=ro&immutable=1', uri=True)

    def item(self, scene, sdc):
        rec = torch.load(io.BytesIO(zlib.decompress(self.con.execute('SELECT payload FROM scenes WHERE id=?', (scene,)).fetchone()[0])), weights_only=True, map_location='cpu')
        g = self.target_graph(rec, sdc, rec['ranks'][sdc][:32], training=False)
        if any(g['agent'][k].shape[1] != 21 for k in ('position', 'heading', 'velocity', 'valid_mask')) or 'loss_valid' in g['agent'] or 'target' in g['agent']:
            L.stop(8, 'a future frame is in the model input')
        return g

    def predict(self, model, graph, pose, device):
        batch = self.Batch.from_data_list([graph]).to(device); modes, scores, _ = self.center_prediction(model, batch)
        local = modes[0, :, :, :2].cpu().numpy().astype(np.float64); c, s = math.cos(pose[2]), math.sin(pose[2])
        return local @ np.array([[c, s], [-s, c]]) + np.array([pose[0], pose[1]]), scores[0].cpu().numpy()


def main():
    name, device, roots = sys.argv[1], sys.argv[2], sys.argv[3:]; L.free_gate(L.START_FREE); roots = __import__('ego_arrays').all_roots() if roots == ['all'] else roots; torch.set_num_threads(1)
    common = {r: L.OUT / 'common' / f'{r}.npz' for r in roots}; missing = [r for r in roots if not common[r].exists()]
    if missing:
        L.stop(8, f'common arrays missing for {len(missing)} roots')
    path = Dense() if name == 'densetnt' else Ndp(); models, digests = {}, {}
    for seed in L.SEEDS:
        data, digests[seed] = L.weight(name, seed); torch.manual_seed(seed); np.random.seed(seed); models[seed] = path.load(data, seed).to(device).eval(); del data
        print('WEIGHT_OK', name, seed, digests[seed], flush=True)
    code = {p.name: L.sha(p) for p in sorted(Path(__file__).resolve().parent.glob('*.py'))}; hardware = torch.cuda.get_device_name(0) if device.startswith('cuda') else 'cpu'
    for root in roots:
        L.yield_point(); todo = []
        for seed in L.SEEDS:
            d = L.OUT / 'pred' / name / str(seed); d.mkdir(parents=True, exist_ok=True); f = d / f'{root}.npz'
            if L.finished(f): print('ALREADY', name, seed, root, flush=True)
            else: todo.append((seed, f))
        if not todo:
            continue
        L.free_gate(L.ROOT_FREE)
        if not L.finished(common[root]): L.stop(8, 'common arrays unfinished')
        z = np.load(common[root]); n = len(z['scene']); path.open(root); got = {s: ([], [], []) for s, _ in todo}; sec = dict(input=0.0, **{str(s): 0.0 for s, _ in todo})
        with torch.inference_mode():
            for i in range(n):
                t = time.perf_counter(); item = path.item(str(z['scene'][i]), int(z['sdc'][i])); sec['input'] += time.perf_counter() - t
                for seed, _ in todo:
                    t = time.perf_counter(); xy, sc = path.predict(models[seed], item, z['pose'][i], device); sec[str(seed)] += time.perf_counter() - t
                    if xy.shape != (6, 60, 2) or sc.shape != (6,) or not np.isfinite(xy).all() or not np.isfinite(sc).all(): L.stop(8, 'a prediction has another shape or a non-finite value')
                    got[seed][0].append(np.asarray(xy, np.float64)); got[seed][1].append(np.asarray(sc, np.float64)); got[seed][2].append(int(sc.argmax()))
        for seed, f in todo:
            d = L.save_npz(f, scene=z['scene'], sdc=z['sdc'], xy60=np.asarray(got[seed][0]), scores=np.asarray(got[seed][1]), top=np.asarray(got[seed][2], np.int8))
            L.save_json(L.receipt(f), dict(model=name, seed=seed, root=root, records=n, sha256=d, weight_sha256=digests[seed], common_sha256=L.sha(common[root]), code=code, device=device, hardware=hardware,
                                           torch=torch.__version__, seconds=sec[str(seed)], seconds_input=sec['input'], frame='WOMD world xy metres, float64; modes in native order; top = first maximum of scores'))
            print('PRED', name, seed, root, 'records', n, 'ms_per_forward', round(1000 * sec[str(seed)] / n, 1), 'input_ms', round(1000 * sec['input'] / n, 1), 'sha256', d, flush=True)
    print('FORWARD_OK', name, 'roots', len(roots), flush=True)


if __name__ == '__main__':
    main()
