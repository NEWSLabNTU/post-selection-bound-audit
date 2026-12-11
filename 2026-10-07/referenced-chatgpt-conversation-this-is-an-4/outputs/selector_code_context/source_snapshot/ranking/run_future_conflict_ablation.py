import json, random
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from skill_context_selector_v2.data import scene_gains
from skill_future_selector_v1_1.core import PROTOCOL

ROOT=Path("/root/autodl-tmp/skill_context_selector_workspace_v2")
FOLDS=range(5)
VARIANTS=["BASE","RATE","EXPOSURE","SHAPE","ALL"]

SEED=20261006
UPDATES=100
PAIRS=512
EPS=1e-5
DEVICE="cuda:0"

random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
torch.cuda.manual_seed_all(SEED)

T=np.asarray(PROTOCOL["forecast_times_s"],dtype=np.float32)
DT=np.diff(T)


def agent_extra(F,variant):
    # existing future_features:
    # 0:6 distance
    # 6:12 distance change
    # 12 min distance
    # 13 time-to-min
    # 14 max distance reduction
    # 15 final lateral
    d=F[:,:6]

    closing=-(np.diff(d,axis=1)/DT[None,:])

    rate=np.column_stack([
        closing.max(1),
        np.maximum(closing,0).mean(1),
        closing[:,-1],
    ])

    exposure=np.column_stack([
        (d<5).mean(1),
        (d<10).mean(1),
        (d<20).mean(1),
        (1/(1+d)).mean(1),
    ])

    dmin=d.min(1)
    approach=d[:,0]-dmin
    recovery=d[:,-1]-dmin

    shape=np.column_stack([
        approach,
        recovery,
        np.minimum(approach,recovery),
        np.ptp(d,axis=1),
    ])

    if variant=="RATE": return rate
    if variant=="EXPOSURE": return exposure
    if variant=="SHAPE": return shape
    if variant=="ALL":
        return np.column_stack([rate,exposure,shape])

    return np.empty((len(F),0),np.float32)


def extra_action(X,variant):
    if variant=="BASE":
        return np.empty((len(X),0),np.float32)

    # pairs(future_features):
    # outgoing 16 | incoming 16 | diff 16 | absdiff 16
    fo=X[:,120:136]
    fi=X[:,136:152]

    go=agent_extra(fo,variant)
    gi=agent_extra(fi,variant)

    return np.column_stack([
        go,gi,gi-go,np.abs(gi-go)
    ]).astype(np.float32)


def load_raw(fold,sid,train):
    part="train" if train else "test"
    X=np.load(
        ROOT/"folds"/str(fold)/"features"/part/f"{sid}.npz"
    )["X"].astype(np.float32)

    g=scene_gains(ROOT,sid)
    y=np.asarray(g["D"]).ravel().astype(np.float32)
    return X,y,float(g["J0"])


class Net(nn.Module):
    def __init__(self,d):
        super().__init__()
        self.net=nn.Sequential(
            nn.LayerNorm(d),
            nn.Linear(d,64),nn.SiLU(),
            nn.Linear(64,32),nn.SiLU(),
            nn.Linear(32,1)
        )

    def forward(self,x):
        return self.net(x).squeeze(-1)


def scene_loss(model,X,gain,rng):
    score=model(X)
    valid=gain.abs()>EPS

    target=(gain[valid]>0).float()
    bce=F.binary_cross_entropy_with_logits(
        score[valid],target
    )

    n=len(gain)
    ia=torch.from_numpy(rng.integers(0,n,PAIRS)).long().to(DEVICE)
    ib=torch.from_numpy(rng.integers(0,n,PAIRS)).long().to(DEVICE)

    delta=gain[ia]-gain[ib]
    keep=delta.abs()>EPS

    rank=F.softplus(
        -torch.sign(delta[keep])*
        (score[ia[keep]]-score[ib[keep]])
    ).mean()

    # reproduces previous BCE_RANK_NOOP exactly:
    return 2*bce + rank


def run(variant):
    allrows=[]

    print("\n"+"#"*65)
    print("VARIANT",variant)
    print("#"*65)

    for fold in FOLDS:
        sp=json.load(open(
            ROOT/"folds"/str(fold)/"splits.json"
        ))

        train_raw=[
            load_raw(fold,sid,True)
            for sid in sp["outer_train"]
        ]

        # train-only normalization for new features
        extras=[
            extra_action(X,variant)
            for X,_,_ in train_raw
        ]

        if variant!="BASE":
            cat=np.concatenate(extras)
            mu=cat.mean(0)
            sd=cat.std(0)
            sd[sd<1e-6]=1
        else:
            mu=sd=None

        def aug(X):
            E=extra_action(X,variant)
            if variant=="BASE":
                return X
            return np.column_stack([
                X,(E-mu)/sd
            ]).astype(np.float32)

        train=[
            (
                torch.from_numpy(aug(X)).to(DEVICE),
                torch.from_numpy(y).to(DEVICE)
            )
            for X,y,_ in train_raw
        ]

        torch.manual_seed(SEED+fold)
        model=Net(train[0][0].shape[1]).to(DEVICE)

        opt=torch.optim.AdamW(
            model.parameters(),
            lr=1e-3,
            weight_decay=1e-4
        )

        rng=np.random.default_rng(SEED+fold)

        for _ in range(UPDATES):
            model.train()
            opt.zero_grad()
            loss=0

            for X,y in train:
                loss += scene_loss(
                    model,X,y,rng
                )/len(train)

            loss.backward()
            torch.nn.utils.clip_grad_norm_(
                model.parameters(),5
            )
            opt.step()

        rows=[]

        model.eval()
        with torch.no_grad():
            for sid in sp["outer_test"]:
                X,y,j0=load_raw(fold,sid,False)

                score=model(
                    torch.from_numpy(aug(X)).to(DEVICE)
                ).cpu().numpy()

                ix=int(score.argmax())

                if score[ix] <= 0:
                    U=E=0.
                    chosen=False
                else:
                    U=float(y[ix])
                    E=U-float(y.mean())
                    chosen=True

                rows.append((U,E,j0,max(0,float(y.max())),chosen))

        allrows.extend(rows)

        U=np.array([r[0] for r in rows])
        E=np.array([r[1] for r in rows])

        print(
            f"Fold {fold}: "
            f"U={U.mean():+.6f} "
            f"E={E.mean():+.6f}"
        )

    U=np.array([r[0] for r in allrows])
    E=np.array([r[1] for r in allrows])
    J=np.array([r[2] for r in allrows])
    G=np.array([r[3] for r in allrows])
    sw=np.array([r[4] for r in allrows])

    print(
        f"SUMMARY {variant}: "
        f"U={U.mean():+.6f} | "
        f"E={E.mean():+.6f} | "
        f"ADE improve={100*U.mean()/J.mean():+.3f}% | "
        f"capture={100*U.mean()/G.mean():+.2f}% | "
        f"beneficial={100*(U[sw]>EPS).mean():.1f}% | "
        f"positive folds pending above"
    )


for v in VARIANTS:
    run(v)
