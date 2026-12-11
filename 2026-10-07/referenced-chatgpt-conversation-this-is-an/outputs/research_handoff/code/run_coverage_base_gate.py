import json
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from skill_context_selector_v2.data import scene_gains


ROOT = Path("/root/autodl-tmp/skill_context_selector_workspace_v2")

SEEDS = [20261006]

VARIANTS = ["BASE"]

DEVICE = "cuda:0"
UPDATES = 100
PAIRS = 512
EPS = 1e-5
COVERAGE_DIM = 36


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

            rows.append({
                "seed": seed,
                "fold": fold,
                "scene": sid,
                "variant": variant,
                "U": U,
                "J0": j0,
                "swapped": swapped,
            })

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
# BASE reproduction gate (reconstructed from the final chat design)
# ============================================================
expected = np.array([0.009859, -0.005279, 0.010794, 0.019691, 0.005756])
observed = []
for fold in range(5):
    fold_rows = [r for r in rows if r["variant"] == "BASE" and r["fold"] == fold]
    assert len(fold_rows) == 20
    observed.append(np.mean([r["U"] for r in fold_rows]))
observed = np.asarray(observed)
assert np.isfinite(observed).all()
print("\nBASE REPRODUCTION GATE")
for fold, (obs, exp) in enumerate(zip(observed, expected)):
    print(f"Fold {fold}: observed={obs:+.6f} expected={exp:+.6f} diff={obs-exp:+.6e}")
print(f"Observed mean U: {observed.mean():+.6f}")
print(f"Expected mean U: {expected.mean():+.6f}")
tol = 2e-6
if np.max(np.abs(observed - expected)) <= tol:
    print("GATE: PASS")
else:
    raise RuntimeError("GATE: FAIL — BASE did not reproduce previous result.")

