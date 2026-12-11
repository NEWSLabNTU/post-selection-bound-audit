import json
import hashlib
import re
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from skill_context_selector_v2.data import scene_gains


ROOT = Path("/root/autodl-tmp/skill_context_selector_workspace_v2")

SEEDS = [
    20261006,
    20261007,
    20261008,
    20261009,
    20261010,
]

VARIANTS = ["BASE", "COVERAGE"]

DEVICE = "cuda:0"
UPDATES = 100
PAIRS = 512
EPS = 1e-5
COVERAGE_DIM = 36

# Recovery instrumentation only. All training/inference definitions remain original.
CAPTURE_DIR = Path('/root/autodl-tmp/coverage_multiseed_v3_recovery_v1')
ORIGINAL_V3 = Path('/root/autodl-tmp/run_coverage_multiseed_v3.py')
EXPECTED_SOURCE_SHA = 'da5892a8497503b4b7f46f223f0b91c173b2a8789bd1b6d7668d4e31603125c7'
if hashlib.sha256(ORIGINAL_V3.read_bytes()).hexdigest() != EXPECTED_SOURCE_SHA:
    raise RuntimeError('Original v3 source differs; do not silently change the reference.')
CAPTURE_DIR.mkdir(parents=True, exist_ok=False)
(CAPTURE_DIR / 'scores').mkdir()
reference_folds = {}
reference_seed = None
for line in Path('/root/autodl-tmp/coverage_multiseed_v3.log').read_text().splitlines():
    match = re.match(r'\s*SEED\s+(\d+)\s*$', line)
    if match:
        reference_seed = int(match[1])
    match = re.match(r'\s*(BASE|COVERAGE)\s+fold\s+(\d+):\s+U=([+\-\d.eE]+)', line)
    if match:
        arm, fold, value = match.groups()
        key = reference_seed, int(fold), arm
        if key in reference_folds:
            raise RuntimeError('Duplicate archived fold result')
        reference_folds[key] = float(value)
expected_keys = {(s, f, v) for s in SEEDS for f in range(5) for v in VARIANTS}
if set(reference_folds) != expected_keys:
    raise RuntimeError('Archived fold results are incomplete')

def atomic_json(path, value):
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(value, indent=2, allow_nan=False), encoding='utf-8')
    temp.replace(path)

manifest = dict(status='started; incomplete', original_v3_sha256=EXPECTED_SOURCE_SHA,
                protocol_signature=json.loads((ROOT/'protocol.json').read_text())['signature'],
                seeds=SEEDS, variants=VARIANTS, updates=UPDATES,
                numpy_version=np.__version__, torch_version=torch.__version__,
                device=DEVICE, started_unix=time.time(), completed_folds=[],
                note='Repeated original experiment, not restored historical rows')
atomic_json(CAPTURE_DIR/'manifest.json', manifest)

def capture_fold(model, mu, sd, seed, fold, variant, result_rows):
    name = f'seed{seed}_fold{fold}_{variant}'
    atomic_json(CAPTURE_DIR/(name+'_rows.json'), {'rows': result_rows})
    torch.save(dict(state_dict={k:v.detach().cpu() for k,v in model.state_dict().items()},
                    coverage_mu=torch.from_numpy(mu.copy()),
                    coverage_sd=torch.from_numpy(sd.copy()),
                    seed=seed, fold=fold, variant=variant, updates=UPDATES,
                    original_source_sha256=EXPECTED_SOURCE_SHA), CAPTURE_DIR/(name+'.pt'))
    observed = float(np.mean([r['U'] for r in result_rows]))
    expected = reference_folds[(seed, fold, variant)]
    if abs(observed-expected) > 2e-6:
        manifest['status'] = 'reproduction gate FAILED; results are a new run'
        manifest['failed_gate'] = dict(seed=seed, fold=fold, variant=variant,
                                      observed=observed, expected=expected)
        atomic_json(CAPTURE_DIR/'manifest.json', manifest)
        raise RuntimeError(f'Reproduction gate failed: {name}, {observed} vs {expected}')
    print(f'REPRODUCTION_GATE PASS: {name}', flush=True)
    manifest['completed_folds'].append(dict(seed=seed,fold=fold,variant=variant,
                                           observed_U=observed,reference_U=expected,
                                           n_scenes=len(result_rows),completed_unix=time.time()))
    atomic_json(CAPTURE_DIR/'manifest.json', manifest)



# ============================================================
# Data
# ============================================================

def load_scene(fold, sid, train):
    part = "train" if train else "test"

    p = (
        ROOT / "folds" / str(fold)
        / "features" / part / f"{sid}.npz"
    )

    with np.load(p, allow_pickle=False) as z:
        X = z["X"].astype(np.float32)

    g = scene_gains(ROOT, sid)

    y = np.asarray(
        g["D"]
    ).ravel().astype(np.float32)

    j0 = float(g["J0"])

    assert X.shape[1] == 184
    assert len(X) == len(y)
    assert np.isfinite(X).all()
    assert np.isfinite(y).all()

    return X, y, j0


# ============================================================
# Recover outgoing / incoming future descriptors
# ============================================================

def unpack(X):
    assert len(X) % 18 == 0

    m = len(X) // 18

    R = X.reshape(18, m, 184)

    fs = R[:, 0, 120:136].copy()
    fi = R[0, :, 136:152].copy()

    # action-order sanity checks
    err_out = np.max(
        np.abs(
            R[:, :, 120:136]
            - fs[:, None, :]
        )
    )

    err_in = np.max(
        np.abs(
            R[:, :, 136:152]
            - fi[None, :, :]
        )
    )

    assert err_out < 1e-5, err_out
    assert err_in < 1e-5, err_in

    return fs, fi


# ============================================================
# 36D set-conditional coverage
# ============================================================

def coverage(X):
    fs, fi = unpack(X)

    # existing future descriptor:
    # 0:6  ego future distance
    # 6:12 distance reduction
    selected_dist = fs[:, :6]
    selected_reduction = fs[:, 6:12]

    incoming_dist = fi[:, :6]
    incoming_reduction = fi[:, 6:12]

    old_min_dist = selected_dist.min(axis=0)
    old_max_reduction = selected_reduction.max(axis=0)

    rows = []

    for o in range(18):
        keep = np.arange(18) != o

        retained_min_dist = (
            selected_dist[keep].min(axis=0)
        )

        retained_max_reduction = (
            selected_reduction[keep].max(axis=0)
        )

        remove_dist_loss = (
            retained_min_dist - old_min_dist
        )

        remove_reduction_loss = (
            old_max_reduction - retained_max_reduction
        )

        for j in range(len(fi)):
            new_min_dist = np.minimum(
                retained_min_dist,
                incoming_dist[j]
            )

            new_max_reduction = np.maximum(
                retained_max_reduction,
                incoming_reduction[j]
            )

            add_dist = (
                retained_min_dist - new_min_dist
            )

            add_reduction = (
                new_max_reduction - retained_max_reduction
            )

            net_dist = (
                old_min_dist - new_min_dist
            )

            net_reduction = (
                new_max_reduction - old_max_reduction
            )

            row = np.concatenate([
                add_dist,          # 6
                remove_dist_loss,  # 6
                net_dist,          # 6
                add_reduction,         # 6
                remove_reduction_loss, # 6
                net_reduction,         # 6
            ])

            assert len(row) == 36
            rows.append(row)

    E = np.asarray(
        rows,
        dtype=np.float32
    )

    assert E.shape == (
        len(X),
        COVERAGE_DIM
    )

    assert np.isfinite(E).all()

    return E


# ============================================================
# Network
#
# BASE path exactly preserves original:
# LayerNorm(184) -> 64 -> 32 -> 1
#
# Extra branch is created LAST so original BASE weight
# initialization order is preserved.
# ============================================================

class Net(nn.Module):
    def __init__(self):
        super().__init__()

        self.norm = nn.LayerNorm(184)

        self.fc1 = nn.Linear(184, 64)
        self.fc2 = nn.Linear(64, 32)
        self.fc3 = nn.Linear(32, 1)

        # no bias:
        # BASE extra=zeros => exactly zero contribution
        self.extra = nn.Linear(
            COVERAGE_DIM,
            64,
            bias=False
        )

    def forward(self, base, extra):
        h = (
            self.fc1(
                self.norm(base)
            )
            + self.extra(extra)
        )

        h = F.silu(h)
        h = F.silu(self.fc2(h))

        return self.fc3(h).squeeze(-1)


# ============================================================
# BCE2RankNet
# ============================================================

def loss_fn(model, base, extra, y, rng):
    score = model(base, extra)

    # classification
    valid = y.abs() > EPS

    if valid.any():
        target = (
            y[valid] > 0
        ).float()

        bce = F.binary_cross_entropy_with_logits(
            score[valid],
            target
        )
    else:
        bce = score.sum() * 0.0

    # pairwise ranking
    n = len(y)

    ia = torch.from_numpy(
        rng.integers(
            0, n,
            size=PAIRS
        )
    ).long().to(DEVICE)

    ib = torch.from_numpy(
        rng.integers(
            0, n,
            size=PAIRS
        )
    ).long().to(DEVICE)

    delta = y[ia] - y[ib]

    keep = delta.abs() > EPS

    if keep.any():
        direction = torch.sign(
            delta[keep]
        )

        score_diff = (
            score[ia[keep]]
            - score[ib[keep]]
        )

        rank = F.softplus(
            -direction * score_diff
        ).mean()
    else:
        rank = score.sum() * 0.0

    return 2.0 * bce + rank


# ============================================================
# One seed × fold × variant
# ============================================================

def fit_test(seed, fold, variant):
    split = json.load(
        open(
            ROOT / "folds"
            / str(fold)
            / "splits.json"
        )
    )

    train_raw = [
        load_scene(
            fold,
            sid,
            True
        )
        for sid in split["outer_train"]
    ]

    # ----------------------------------------
    # coverage normalization:
    # outer-train only
    # ----------------------------------------

    train_cov = [
        coverage(X)
        for X, _, _ in train_raw
    ]

    cat = np.concatenate(
        train_cov,
        axis=0
    )

    mu = cat.mean(axis=0)
    sd = cat.std(axis=0)

    sd[sd < 1e-6] = 1.0

    def make_extra(X):
        if variant == "BASE":
            return np.zeros(
                (
                    len(X),
                    COVERAGE_DIM
                ),
                dtype=np.float32
            )

        if variant == "COVERAGE":
            return (
                (coverage(X) - mu)
                / sd
            ).astype(np.float32)

        raise ValueError(variant)

    # ----------------------------------------
    # identical random initialization
    # ----------------------------------------

    torch.manual_seed(
        seed + fold
    )

    torch.cuda.manual_seed_all(
        seed + fold
    )

    rng = np.random.default_rng(
        seed + fold
    )

    model = Net().to(DEVICE)

    opt = torch.optim.AdamW(
        model.parameters(),
        lr=1e-3,
        weight_decay=1e-4
    )

    # ----------------------------------------
    # cache train tensors
    # ----------------------------------------

    train = []

    for X, y, _ in train_raw:
        base = torch.from_numpy(
            X
        ).to(DEVICE)

        extra = torch.from_numpy(
            make_extra(X)
        ).to(DEVICE)

        target = torch.from_numpy(
            y
        ).to(DEVICE)

        train.append(
            (base, extra, target)
        )

    # ----------------------------------------
    # train
    # ----------------------------------------

    for _ in range(UPDATES):
        model.train()
        opt.zero_grad()

        total = 0.0

        for base, extra, y in train:
            total += (
                loss_fn(
                    model,
                    base,
                    extra,
                    y,
                    rng
                )
                / len(train)
            )

        total.backward()

        torch.nn.utils.clip_grad_norm_(
            model.parameters(),
            5.0
        )

        opt.step()

    # ----------------------------------------
    # held-out test
    # ----------------------------------------

    rows = []

    model.eval()

    with torch.no_grad():
        for sid in split["outer_test"]:
            X, y, j0 = load_scene(
                fold,
                sid,
                False
            )

            base = torch.from_numpy(
                X
            ).to(DEVICE)

            extra = torch.from_numpy(
                make_extra(X)
            ).to(DEVICE)

            score = (
                model(
                    base,
                    extra
                )
                .cpu()
                .numpy()
            )

            ix = int(
                np.argmax(score)
            )

            if score[ix] <= 0:
                U = 0.0
                swapped = False
            else:
                U = float(
                    y[ix]
                )
                swapped = True

            np.savez_compressed(
                CAPTURE_DIR/'scores'/f'seed{seed}_fold{fold}_{variant}_{sid}.npz',
                score=score, action_index=ix if swapped else -1,
                proposed_action_index=ix, U=U, J0=j0)
            rows.append({
                "seed": seed,
                "fold": fold,
                "scene": sid,
                "variant": variant,
                "U": U,
                "J0": j0,
                "swapped": swapped,
                "action_index": ix if swapped else None,
                "proposed_action_index": ix,
                "score_max": float(score[ix]),
            })

    capture_fold(model, mu, sd, seed, fold, variant, rows)
    return rows


# ============================================================
# Run
# ============================================================

rows = []

for seed in SEEDS:
    print(
        "\n" + "=" * 72
    )
    print(
        f"SEED {seed}"
    )
    print(
        "=" * 72
    )

    for variant in VARIANTS:
        vr = []

        for fold in range(5):
            r = fit_test(
                seed,
                fold,
                variant
            )

            rows.extend(r)
            atomic_json(CAPTURE_DIR/"rows.json", {"rows": rows})
            vr.extend(r)

            print(
                f"{variant:8s} "
                f"fold {fold}: "
                f"U="
                f"{np.mean([x['U'] for x in r]):+.6f}"
            )

        print(
            f"{variant:8s} "
            f"100-scene U="
            f"{np.mean([x['U'] for x in vr]):+.6f}"
        )


# ============================================================
# Paired analysis
# ============================================================

lookup = {
    (
        r["seed"],
        r["scene"],
        r["variant"]
    ): r["U"]
    for r in rows
}

scenes = sorted(
    set(
        r["scene"]
        for r in rows
    )
)

assert len(scenes) == 100


print(
    "\n" + "=" * 72
)
print(
    "PAIRED COVERAGE - BASE"
)
print(
    "=" * 72
)


seed_delta = []

for seed in SEEDS:
    d = np.asarray([
        lookup[
            (
                seed,
                sid,
                "COVERAGE"
            )
        ]
        -
        lookup[
            (
                seed,
                sid,
                "BASE"
            )
        ]

        for sid in scenes
    ])

    seed_delta.append(
        d.mean()
    )

    print(
        f"Seed {seed}: "
        f"mean ΔU={d.mean():+.6f} | "
        f"median={np.median(d):+.6f} | "
        f"scene win={(d > 0).mean()*100:.1f}%"
    )


# ============================================================
# Average seed effect per scene first,
# then bootstrap 100 scenes
# ============================================================

scene_delta = np.asarray([
    np.mean([
        lookup[
            (
                seed,
                sid,
                "COVERAGE"
            )
        ]
        -
        lookup[
            (
                seed,
                sid,
                "BASE"
            )
        ]
        for seed in SEEDS
    ])
    for sid in scenes
])


rng_boot = np.random.default_rng(
    20261020
)

boot = np.asarray([
    rng_boot.choice(
        scene_delta,
        size=len(scene_delta),
        replace=True
    ).mean()
    for _ in range(5000)
])

lo, hi = np.quantile(
    boot,
    [0.025, 0.975]
)


print(
    "\n" + "=" * 72
)
print(
    "FINAL PAIRED RESULT"
)
print(
    "=" * 72
)

print(
    f"Positive seeds      : "
    f"{sum(x > 0 for x in seed_delta)}/5"
)

print(
    f"Mean paired ΔU      : "
    f"{scene_delta.mean():+.6f} m"
)

print(
    f"Median paired ΔU    : "
    f"{np.median(scene_delta):+.6f} m"
)

print(
    f"Scene win rate      : "
    f"{(scene_delta > 0).mean()*100:.1f}%"
)

print(
    f"Bootstrap 95% CI    : "
    f"[{lo:+.6f}, {hi:+.6f}] m"
)


# save raw paired results
out = {
    "seeds": SEEDS,
    "positive_seeds": int(
        sum(x > 0 for x in seed_delta)
    ),
    "seed_mean_delta": [
        float(x)
        for x in seed_delta
    ],
    "mean_paired_delta": float(
        scene_delta.mean()
    ),
    "median_paired_delta": float(
        np.median(scene_delta)
    ),
    "scene_win_rate": float(
        (scene_delta > 0).mean()
    ),
    "bootstrap_ci95": [
        float(lo),
        float(hi)
    ],
}

with open(
    CAPTURE_DIR / "summary.json",
    "w"
) as f:
    json.dump(
        out,
        f,
        indent=2
    )

manifest["status"] = "complete; all 50 fold reproduction gates passed"
manifest["completed_unix"] = time.time()
atomic_json(CAPTURE_DIR/"manifest.json", manifest)
