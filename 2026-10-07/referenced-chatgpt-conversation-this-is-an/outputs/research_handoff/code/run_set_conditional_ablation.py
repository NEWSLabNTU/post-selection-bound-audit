import json, random
from pathlib import Path
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from skill_context_selector_v2.data import scene_gains

ROOT=Path("/root/autodl-tmp/skill_context_selector_workspace_v2")
FOLDS=range(5)
VARIANTS=["BASE","NOVELTY","COVERAGE","ALL"]

SEED=20261006
UPDATES=100
PAIRS=512
EPS=1e-5
DEVICE="cuda:0"

random.seed(SEED)
np.random.seed(SEED)


def load_raw(fold,sid,train):
    part="train" if train else "test"
    X=np.load(
        ROOT/"folds"/str(fold)/"features"/part/f"{sid}.npz"
    )["X"].astype(np.float32)

    g=scene_gains(ROOT,sid)
    y=np.asarray(g["D"]).ravel().astype(np.float32)

    return X,y,float(g["J0"])


def unpack_future(X):
    """
    X[:,120:184] =
      outgoing F16 | incoming F16 | diff F16 | absdiff F16
    """
    M=len(X)//18
    R=X.reshape(18,M,-1)

    fs=R[:,0,120:136].copy()
    fi=R[0,:,136:152].copy()

    # sanity: outgoing/incoming agent features must repeat correctly
    assert np.max(np.abs(
        R[:,:,120:136]-fs[:,None,:]
    )) < 1e-5

    assert np.max(np.abs(
        R[:,:,136:152]-fi[None,:,:]
    )) < 1e-5

    return fs,fi


def fit_descriptor_stats(train_raw):
    agents=[]

    for X,_,_ in train_raw:
        fs,fi=unpack_future(X)
        agents.extend([fs,fi])

    A=np.concatenate(agents,axis=0)

    mu=A.mean(0)
    sd=A.std(0)
    sd[sd<1e-6]=1.

    return mu,sd


def novelty_features(X,desc_mu,desc_sd):
    fs,fi=unpack_future(X)

    zs=(fs-desc_mu)/desc_sd
    zi=(fi-desc_mu)/desc_sd

    M=len(fi)
    rows=[]

    for o in range(18):
        keep=np.arange(18)!=o
        retained=zs[keep]

        # outgoing uniqueness inside original selected set
        do=np.linalg.norm(
            retained-zs[o][None,:],axis=1
        )

        out_min=do.min()
        out_mean=do.mean()
        out_k3=np.sort(do)[:3].mean()

        for j in range(M):
            di=np.linalg.norm(
                retained-zi[j][None,:],axis=1
            )

            in_min=di.min()
            in_mean=di.mean()
            in_k3=np.sort(di)[:3].mean()

            rows.append([
                in_min,in_mean,in_k3,
                out_min,out_mean,out_k3,
                in_min-out_min,
                in_mean-out_mean,
                in_k3-out_k3,
            ])

    return np.asarray(rows,dtype=np.float32)


def coverage_features(X):
    fs,fi=unpack_future(X)

    # Existing F16:
    # 0:6   future ego distance
    # 6:12  distance reduction
    ds=fs[:,:6]
    cs=fs[:,6:12]

    di=fi[:,:6]
    ci=fi[:,6:12]

    old_min_d=ds.min(0)
    old_max_c=cs.max(0)

    M=len(fi)
    rows=[]

    for o in range(18):
        keep=np.arange(18)!=o

        retained_min_d=ds[keep].min(0)
        retained_max_c=cs[keep].max(0)

        # information lost by removing outgoing
        remove_d=retained_min_d-old_min_d
        remove_c=old_max_c-retained_max_c

        for j in range(M):

            new_min_d=np.minimum(
                retained_min_d,di[j]
            )

            new_max_c=np.maximum(
                retained_max_c,ci[j]
            )

            # information newly supplied by incoming
            add_d=retained_min_d-new_min_d
            add_c=new_max_c-retained_max_c

            # net set-level change after complete swap
            net_d=old_min_d-new_min_d
            net_c=new_max_c-old_max_c

            rows.append(np.r_[
                add_d,remove_d,net_d,
                add_c,remove_c,net_c
            ])

    return np.asarray(rows,dtype=np.float32)


def make_extra(X,variant,dm,ds):
    if variant=="BASE":
        return np.empty((len(X),0),np.float32)

    if variant=="NOVELTY":
        return novelty_features(X,dm,ds)

    if variant=="COVERAGE":
        return coverage_features(X)

    if variant=="ALL":
        return np.column_stack([
            novelty_features(X,dm,ds),
            coverage_features(X)
        ]).astype(np.float32)

    raise ValueError(variant)


class Net(nn.Module):
    def __init__(self,d):
        super().__init__()

        self.net=nn.Sequential(
            nn.LayerNorm(d),
            nn.Linear(d,64),
            nn.SiLU(),
            nn.Linear(64,32),
            nn.SiLU(),
            nn.Linear(32,1),
        )

    def forward(self,x):
        return self.net(x).squeeze(-1)


def loss_fn(model,X,gain,rng):
    score=model(X)

    valid=gain.abs()>EPS

    target=(gain[valid]>0).float()

    bce=F.binary_cross_entropy_with_logits(
        score[valid],target
    )

    n=len(gain)

    ia=torch.from_numpy(
        rng.integers(0,n,PAIRS)
    ).long().to(DEVICE)

    ib=torch.from_numpy(
        rng.integers(0,n,PAIRS)
    ).long().to(DEVICE)

    delta=gain[ia]-gain[ib]

    keep=delta.abs()>EPS

    rank=F.softplus(
        -torch.sign(delta[keep])*
        (score[ia[keep]]-score[ib[keep]])
    ).mean()

    # Current best method = BCE2RankNet
    return 2*bce + rank


def run(variant):
    allrows=[]

    print("\n"+"#"*68)
    print("VARIANT",variant)
    print("#"*68)

    for fold in FOLDS:

        split=json.load(open(
            ROOT/"folds"/str(fold)/"splits.json"
        ))

        train_raw=[
            load_raw(fold,sid,True)
            for sid in split["outer_train"]
        ]

        # train-fold-only statistics
        dm,ds=fit_descriptor_stats(train_raw)

        extras=[
            make_extra(X,variant,dm,ds)
            for X,_,_ in train_raw
        ]

        if variant!="BASE":
            cat=np.concatenate(extras)

            em=cat.mean(0)
            es=cat.std(0)
            es[es<1e-6]=1.
        else:
            em=es=None

        def augment(X):
            E=make_extra(X,variant,dm,ds)

            if variant=="BASE":
                return X

            return np.column_stack([
                X,(E-em)/es
            ]).astype(np.float32)

        train=[
            (
                torch.from_numpy(
                    augment(X)
                ).to(DEVICE),

                torch.from_numpy(
                    y
                ).to(DEVICE)
            )
            for X,y,_ in train_raw
        ]

        torch.manual_seed(SEED+fold)

        model=Net(
            train[0][0].shape[1]
        ).to(DEVICE)

        opt=torch.optim.AdamW(
            model.parameters(),
            lr=1e-3,
            weight_decay=1e-4
        )

        rng=np.random.default_rng(
            SEED+fold
        )

        for _ in range(UPDATES):

            model.train()
            opt.zero_grad()

            L=0.

            for X,y in train:
                L += loss_fn(
                    model,X,y,rng
                )/len(train)

            L.backward()

            torch.nn.utils.clip_grad_norm_(
                model.parameters(),5.
            )

            opt.step()

        rows=[]

        model.eval()

        with torch.no_grad():

            for sid in split["outer_test"]:

                X,y,j0=load_raw(
                    fold,sid,False
                )

                score=model(
                    torch.from_numpy(
                        augment(X)
                    ).to(DEVICE)
                ).cpu().numpy()

                ix=int(score.argmax())

                if score[ix] <= 0:
                    U=E=0.
                    swap=False
                else:
                    U=float(y[ix])
                    E=U-float(y.mean())
                    swap=True

                rows.append((
                    U,E,j0,
                    max(0.,float(y.max())),
                    swap
                ))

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
    SW=np.array([r[4] for r in allrows])

    print(
        f"SUMMARY {variant}: "
        f"U={U.mean():+.6f} | "
        f"E={E.mean():+.6f} | "
        f"ADE improve="
        f"{100*U.mean()/J.mean():+.3f}% | "
        f"capture="
        f"{100*U.mean()/G.mean():+.2f}% | "
        f"beneficial="
        f"{100*(U[SW]>EPS).mean():.1f}%"
    )


for variant in VARIANTS:
    run(variant)
