"""Unchanged SiLU184/64/32/1 BCE2RankNet; train/test data access separated."""
import os
from pathlib import Path
import numpy as np
from .common import read, write, sha, require, digest, save_npz, commit, verify_commit
from .panel import panel, require_alignment
from .frontend import feature
from .gains import verified_gain
from .features import select


def ranker():
    import torch.nn as nn
    class Ranker(nn.Module):
        def __init__(self):
            super().__init__()
            self.net = nn.Sequential(nn.LayerNorm(184), nn.Linear(184, 64), nn.SiLU(),
                                     nn.Linear(64, 32), nn.SiLU(), nn.Linear(32, 1))

        def forward(self, x):
            return self.net(x).squeeze(-1)
    return Ranker()


def scene_loss(model, x, gain, rng, pairs=512, eps=1e-5):
    import torch
    import torch.nn.functional as F
    score = model(x)
    valid = gain.abs() > eps
    bce = F.binary_cross_entropy_with_logits(score[valid], (gain[valid] > 0).float()) if valid.any() else score.sum() * 0
    n = len(gain)
    if n:
        ia = torch.from_numpy(rng.integers(0, n, size=pairs)).long().to(gain.device)
        ib = torch.from_numpy(rng.integers(0, n, size=pairs)).long().to(gain.device)
        delta = gain[ia] - gain[ib]
        keep = delta.abs() > eps
        rank = F.softplus(-torch.sign(delta[keep]) * (score[ia[keep]] - score[ib[keep]])).mean() if keep.any() else score.sum() * 0
    else:
        rank = score.sum() * 0
    return 2 * bce + rank


def train(c, model_name):
    import torch
    p = panel(c)
    require_alignment(c)
    provenance = read(Path(c['run_root']) / 'audit/feature_provenance.json')
    require(provenance['passed'] and provenance['contract'] == p['contract'], 'Features not verified')
    t = c['training']
    torch.set_num_threads(4)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.backends.cudnn.benchmark = False
    os.environ.setdefault('CUBLAS_WORKSPACE_CONFIG', ':4096:8')
    torch.use_deterministic_algorithms(True)
    device = c['selector_device']
    runtime = dict(torch=torch.__version__, numpy=np.__version__, device=device, TF32=False,
                   threads=torch.get_num_threads(), deterministic=True)
    by_id = {e['scene_id']: e for e in p['entries']}
    for seed in t['seeds']:
        for f in range(5):
            out = Path(c['run_root']) / 'training' / model_name / str(seed) / str(f)
            contract = digest([p['contract'], model_name, seed, f, runtime])
            done = out / 'complete.json'
            if done.exists():
                verify_commit(done, contract)
                continue
            train_ids, test_ids = (p['splits'][str(f)][k] for k in ('outer_train', 'outer_test'))
            tensors, train_files = [], {}
            for sid in train_ids:
                x = feature(c, model_name, f, 'train', sid)
                gain = verified_gain(c, model_name, sid)['D'].ravel().astype(np.float32)
                require(len(x) == len(gain), 'Feature/gain ordering mismatch')
                if len(gain):
                    tensors.append((torch.from_numpy(x).to(device), torch.from_numpy(gain).to(device)))
                train_files[sid] = sha(Path(c['run_root']) / 'gains' / model_name / (sid + '.npz'))
            require(bool(tensors), 'No train swaps')
            torch.manual_seed(seed + f)
            if torch.cuda.is_available():
                torch.cuda.manual_seed_all(seed + f)
            model = ranker().to(device)
            require(sum(p.numel() for p in model.parameters()) == 14321, 'Architecture changed')
            optimizer = torch.optim.AdamW(model.parameters(), lr=t['lr'], weight_decay=t['weight_decay'])
            rng = np.random.default_rng(seed + f)
            for update in range(t['updates']):
                model.train()
                optimizer.zero_grad()
                total = 0.
                for x, gain in tensors:
                    total += scene_loss(model, x, gain, rng, t['pairs'], t['epsilon_m']) / len(train_ids)
                require(bool(torch.isfinite(total)), 'Nonfinite training loss')
                total.backward()
                torch.nn.utils.clip_grad_norm_(model.parameters(), t['clip'])
                optimizer.step()
            model.eval()
            out.mkdir(parents=True, exist_ok=True)
            state = out / 'ranker.pt'
            temporary = state.with_suffix('.partial')
            torch.save(dict(state_dict=model.cpu().state_dict(), contract=contract, K=c['K'][model_name],
                            architecture='LayerNorm184/64/32/1_SiLU', training=t), temporary)
            temporary.replace(state)
            model.to(device)
            reload = ranker().to(device)
            reload.load_state_dict(torch.load(state, map_location=device, weights_only=True)['state_dict'])
            reload.eval()
            rows, files = [], [state]
            with torch.inference_mode():
                for sid in test_ids:
                    x = feature(c, model_name, f, 'test', sid)
                    tensor = torch.from_numpy(x).to(device)
                    scores = model(tensor).cpu().numpy()
                    require(np.array_equal(scores, reload(tensor).cpu().numpy()), 'Checkpoint reload score mismatch')
                    ix, selected = select(scores, p['native_N'][model_name][sid], c['K'][model_name])
                    score_path = out / 'scores' / (sid + '.npz')
                    save_npz(score_path, scores=scores)
                    files.append(score_path)
                    rows.append(dict(scene_id=sid, action_index=ix, selected_ranks=list(selected),
                                     max_score=float(scores.max()) if len(scores) else None,
                                     feature_sha256=sha(Path(c['run_root']) / 'features' / model_name / str(f) / 'test' / (sid + '.npz'))))
            decisions = out / 'decisions.json'
            write(decisions, dict(contract=contract, model=model_name, seed=seed, fold=f, rows=rows,
                                  heldout_gain_read_for_selection=False, runtime=runtime, train_gain_files=train_files))
            files.append(decisions)
            commit(done, contract, files, runtime=runtime, train_gain_files=train_files)
            print('%s seed%d fold%d:100 updates,20 held-out decisions committed.' % (model_name, seed, f), flush=True)
