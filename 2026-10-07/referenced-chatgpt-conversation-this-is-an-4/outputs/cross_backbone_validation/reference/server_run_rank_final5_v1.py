import json, random
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from skill_context_selector_v2.data import scene_gains

ROOT = Path("/root/autodl-tmp/skill_context_selector_workspace_v2")
FOLDS = [0,1,2,3,4]

SEED = 20261006
UPDATES = 100
LR = 1e-3
WD = 1e-4
PAIRS = 512
EPS = 1e-5

VARIANTS = [
    "RANK_ONLY",
    "BCE_RANK_NOOP",
]

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)


class Ranker(nn.Module):
    def __init__(self, d=184):
        super().__init__()
        self.net = nn.Sequential(
            nn.LayerNorm(d),
            nn.Linear(d,64),
            nn.SiLU(),
            nn.Linear(64,32),
            nn.SiLU(),
            nn.Linear(32,1),
        )

    def forward(self,x):
        return self.net(x).squeeze(-1)


def load_scene(fold,sid,train=True):
    part="train" if train else "test"
    p=ROOT/"folds"/str(fold)/"features"/part/f"{sid}.npz"

    with np.load(p) as z:
        X=z["X"].astype(np.float32)

    g=scene_gains(ROOT,sid)
    y=np.asarray(g["D"]).ravel().astype(np.float32)
    j=float(g["J0"])

    assert len(X)==len(y)
    return torch.from_numpy(X),torch.from_numpy(y),j


def pair_loss(score,gain,rng):
    n=len(gain)

    ia=torch.from_numpy(
        rng.integers(0,n,size=PAIRS)
    ).long()

    ib=torch.from_numpy(
        rng.integers(0,n,size=PAIRS)
    ).long()

    dg=gain[ia]-gain[ib]
    keep=dg.abs()>EPS

    if not keep.any():
        return score.sum()*0

    direction=torch.sign(dg[keep])
    diff=score[ia[keep]]-score[ib[keep]]

    return F.softplus(-direction*diff).mean()


def noop_loss(score,gain):
    valid=gain.abs()>EPS

    if not valid.any():
        return score.sum()*0

    # no-op score固定为0
    # gain>0 -> swap score应 > 0
    # gain<0 -> swap score应 < 0
    direction=torch.sign(gain[valid])

    return F.softplus(
        -direction*score[valid]
    ).mean()


def scene_loss(model,X,gain,variant,rng):
    score=model(X)

    valid=gain.abs()>EPS

    if valid.any():
        target=(gain[valid]>0).float()
        bce=F.binary_cross_entropy_with_logits(
            score[valid],target
        )
    else:
        bce=score.sum()*0

    rank=pair_loss(score,gain,rng)
    noop=noop_loss(score,gain)

    if variant=="BCE_ONLY":
        return bce
    if variant=="RANK_ONLY":
        return rank
    if variant=="BCE_RANK":
        return bce+rank
    if variant=="BCE_RANK_NOOP":
        return bce+rank+noop

    raise ValueError(variant)


def evaluate(model,fold,test_ids,variant):
    rows=[]
    model.eval()

    with torch.no_grad():
        for sid in test_ids:
            X,gain,j0=load_scene(fold,sid,False)

            score=model(X).numpy()
            gain=gain.numpy()

            ix=int(np.argmax(score))

            if variant == "RANK_ONLY":
                chosen=ix
                U=float(gain[ix])
                E=U-float(gain.mean())
            else:
                if score[ix] <= 0:
                    chosen=None
                    U=0.
                    E=0.
                else:
                    chosen=ix
                    U=float(gain[ix])
                    E=U-float(gain.mean())

            G1=max(0.,float(gain.max()))

            rel=np.maximum(gain,0)

            if rel.max()>0:
                order=np.argsort(-score)[:10]
                ideal=np.argsort(-rel)[:10]

                def dcg(idx):
                    r=rel[idx]
                    return float(np.sum(
                        r/np.log2(np.arange(2,len(r)+2))
                    ))

                ndcg=dcg(order)/dcg(ideal)
            else:
                ndcg=np.nan

            oracle=int(np.argmax(gain))
            order=np.argsort(-score)
            rank=int(np.where(order==oracle)[0][0])+1

            rows.append(dict(
                sid=sid,
                U=U,
                E=E,
                J0=j0,
                G1=G1,
                chosen=chosen,
                ndcg=ndcg,
                oracle_rank=rank/len(gain),
            ))

    return rows


def run_variant(variant):
    allrows=[]

    print("\n"+"#"*72)
    print("VARIANT:",variant)
    print("#"*72)

    for fold in FOLDS:
        split=json.load(
            open(ROOT/"folds"/str(fold)/"splits.json")
        )

        train_ids=split["outer_train"]
        test_ids=split["outer_test"]

        train=[
            load_scene(fold,sid,True)[:2]
            for sid in train_ids
        ]

        torch.manual_seed(SEED+fold)
        model=Ranker()

        opt=torch.optim.AdamW(
            model.parameters(),
            lr=LR,
            weight_decay=WD,
        )

        rng=np.random.default_rng(SEED+fold)

        for u in range(1,UPDATES+1):
            model.train()
            opt.zero_grad()

            loss=0.
            for X,g in train:
                loss += scene_loss(
                    model,X,g,variant,rng
                )/len(train)

            loss.backward()
            torch.nn.utils.clip_grad_norm_(
                model.parameters(),5.
            )
            opt.step()

        rows=evaluate(model,fold,test_ids,variant)
        allrows.extend(rows)

        U=np.array([r["U"] for r in rows])
        E=np.array([r["E"] for r in rows])

        print(
            f"Fold {fold}: "
            f"U={U.mean():+.6f} "
            f"E={E.mean():+.6f}"
        )

    U=np.array([r["U"] for r in allrows])
    E=np.array([r["E"] for r in allrows])
    J=np.array([r["J0"] for r in allrows])
    G=np.array([r["G1"] for r in allrows])

    nd=np.array([
        r["ndcg"] for r in allrows
        if np.isfinite(r["ndcg"])
    ])

    swaps=np.array([
        r["chosen"] is not None
        for r in allrows
    ])

    rp=np.array([
        r["oracle_rank"]
        for r in allrows
    ])

    out=dict(
        variant=variant,
        mean_U=float(U.mean()),
        mean_E=float(E.mean()),
        relative_pct=float(100*U.mean()/J.mean()),
        capture_pct=float(100*U.mean()/G.mean()),
        beneficial_pct=float(
            100*(U[swaps]>EPS).mean()
        ) if swaps.any() else np.nan,
        ndcg10=float(nd.mean()),
        oracle_rank_pct=float(100*rp.mean()),
        p10=float(np.quantile(U,.1)),
        worst=float(U.min()),
    )

    print(out)
    return out


results=[run_variant(v) for v in VARIANTS]

print("\n"+"="*100)
print("FINAL COMPARISON")
print("="*100)

print(
    f"{'Variant':<20}"
    f"{'U':>10}"
    f"{'E':>10}"
    f"{'Rel%':>9}"
    f"{'Capture%':>10}"
    f"{'Benef%':>10}"
    f"{'NDCG':>9}"
    f"{'OracleRank%':>13}"
)

for r in results:
    print(
        f"{r['variant']:<20}"
        f"{r['mean_U']:>+10.5f}"
        f"{r['mean_E']:>+10.5f}"
        f"{r['relative_pct']:>+9.2f}"
        f"{r['capture_pct']:>+10.2f}"
        f"{r['beneficial_pct']:>10.1f}"
        f"{r['ndcg10']:>9.3f}"
        f"{r['oracle_rank_pct']:>13.1f}"
    )
