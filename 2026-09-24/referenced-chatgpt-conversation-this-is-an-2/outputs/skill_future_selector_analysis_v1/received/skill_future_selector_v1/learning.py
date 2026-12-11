"""Small supervised modules. No target/gain file is accessible from predict/select."""
import os
import time
from pathlib import Path
import numpy as np
from .core import *
from .data import scene_inputs, scene_targets, scene_gains

def runtime(device):
    os.environ['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'
    import torch
    require(torch.cuda.is_available() and str(device).startswith('cuda'), 'Enable GPU mode first')
    torch.set_num_threads(4)
    torch.use_deterministic_algorithms(True)
    torch.backends.cudnn.benchmark = False
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    return torch, dict(torch=torch.__version__, numpy=np.__version__, cuda=torch.version.cuda,
                       GPU=torch.cuda.get_device_name(device), device=device, TF32=False)

def seed(torch):
    torch.manual_seed(SEED); torch.cuda.manual_seed_all(SEED)

def mlp(torch, widths):
    layers = []
    for j,(a,b) in enumerate(zip(widths[:-1],widths[1:])):
        layers.append(torch.nn.Linear(a,b))
        if j < len(widths)-2:
            layers.append(torch.nn.ReLU())
    return torch.nn.Sequential(*layers)

def make_vae(torch):
    class VAE(torch.nn.Module):
        def __init__(self):
            super().__init__()
            def stack(din,dout):
                return torch.nn.Sequential(torch.nn.Linear(din,128),torch.nn.LayerNorm(128),torch.nn.ReLU(),
                    torch.nn.Linear(128,128),torch.nn.LayerNorm(128),torch.nn.ReLU(),torch.nn.Linear(128,dout))
            self.encoder=stack(60,16); self.decoder=stack(8,60)
        def encode(self,x):
            return self.encoder(x.reshape(len(x),60)).chunk(2,-1)
        def decode(self,z):
            return self.decoder(z).reshape(len(z),30,2)
    return VAE()

def vae_and_stats(c,device):
    import torch
    vae=make_vae(torch)
    vae.load_state_dict(torch.load(c['model']['vae_weights'],map_location='cpu',weights_only=True),strict=True)
    vae=vae.to(device).eval().requires_grad_(False)
    st=torch.load(c['model']['z_stats'],map_location='cpu',weights_only=True)
    zm=st['mean'].to(device).reshape(1,8); zs=st['std'].to(device).reshape(1,8).clamp_min(1e-4)
    require(torch.isfinite(zm).all() and torch.isfinite(zs).all(), 'Bad frozen latent statistics')
    return vae,zm,zs

def tensor(a,device):
    import torch
    return torch.as_tensor(np.asarray(a),dtype=torch.float32,device=device)

def norm_fit(x,w):
    w=np.asarray(w,dtype=np.float64); w=w/w.sum()
    mean=(x*w[:,None]).sum(0); std=np.sqrt(((x-mean)**2*w[:,None]).sum(0))
    std=np.where(std>1e-6,std,1.)
    return mean.astype(np.float32),std.astype(np.float32)

def save_state(path, value):
    import torch
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix('.partial');torch.save(value,temp);temp.replace(path)

def motion_fit(root,c,train_ids,path,device,epochs=None):
    import torch
    epochs=PROTOCOL['motion_epochs'] if epochs is None else epochs
    expected=dict(signature=c['signature'],train_ids=sorted(train_ids),epochs=epochs,kind='motion')
    meta=Path(path).with_suffix('.json')
    if meta.exists():
        record=read(meta)
        require(record['contract']==expected and sha(path)==record['sha256'],'Motion cache mismatch')
        return load_motion(path,c,device)
    xs=[];ys=[];ws=[];supervised=[]
    for sid in sorted(train_ids):
        inp=scene_inputs(root,sid); target=scene_targets(root,sid)
        mask=target['complete_vehicle']
        if mask.any():
            xs.append(inp['motion'][mask]);ys.append(target['future_local'][mask]);ws.extend([1/mask.sum()]*mask.sum())
            supervised.append(sid)
    require(len(supervised)>=max(3,len(train_ids)//2),'Too few training logs with complete vehicle futures')
    x=np.concatenate(xs);y=np.concatenate(ys);w=np.asarray(ws,dtype=np.float32);w/=w.sum()
    mean,std=norm_fit(x,w);xt=tensor((x-mean)/std,device);yt=tensor(y,device);wt=tensor(w,device)
    vae,zm,zs=vae_and_stats(c,device)
    with torch.no_grad():
        mu=vae.encode(yt)[0]; zt=(mu-zm)/zs
    seed(torch); model=mlp(torch,PROTOCOL['motion_widths']).to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=PROTOCOL['motion_lr'],weight_decay=PROTOCOL['weight_decay'])
    start=time.perf_counter()
    for epoch in range(epochs):
        model.train();opt.zero_grad(set_to_none=True)
        q=model(xt);pred=vae.decode(q*zs+zm)
        lz=(q-zt).square().mean(1)
        ly=torch.nn.functional.smooth_l1_loss(pred,yt,reduction='none').mean((1,2))
        loss=((lz+PROTOCOL['trajectory_weight']*ly)*wt).sum()
        require(torch.isfinite(loss),'Nonfinite motion loss')
        loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5.);opt.step()
    require(all(p.grad is None for p in vae.parameters()),'Frozen VAE acquired gradients')
    save_state(path,dict(model=model.cpu().state_dict(),mean=torch.from_numpy(mean),std=torch.from_numpy(std)))
    write(meta,dict(contract=expected,sha256=sha(path),training_vehicles=len(x),training_logs=len(supervised),
                    final_training_loss=float(loss.detach()),elapsed_s=time.perf_counter()-start))
    return load_motion(path,c,device)

def load_motion(path,c,device):
    import torch
    state=torch.load(path,map_location=device,weights_only=True)
    model=mlp(torch,PROTOCOL['motion_widths']).to(device);model.load_state_dict(state['model']);model.eval()
    vae,zm,zs=vae_and_stats(c,device)
    return dict(model=model,vae=vae,zmean=zm,zstd=zs,mean=state['mean'],std=state['std'],device=device)

def motion_predict(bundle, inputs):
    import torch
    predicted=cv_predictions(inputs).astype(np.float32)
    mask=inputs['skill_eligible']  # Exclusively current/historical availability.
    if mask.any():
        with torch.no_grad():
            x=tensor(inputs['motion'][mask],bundle['device'])
            q=bundle['model']((x-bundle['mean'])/bundle['std'])
            local=bundle['vae'].decode(q*bundle['zstd']+bundle['zmean']).cpu().numpy()
        require(np.isfinite(local).all(),'Nonfinite skill future; stop, do not silently fall back')
        predicted[mask]=skill_to_world(local,inputs['present'][mask])
    return predicted

def selector_fit(root,c,train_ids,feature_map,path,device,epochs=None):
    import torch
    epochs=PROTOCOL['selector_epochs'] if epochs is None else epochs
    expected=dict(signature=c['signature'],train_ids=sorted(train_ids),epochs=epochs,kind='selector',
                  feature_hashes={sid:sha(feature_map[sid]) for sid in sorted(train_ids)})
    meta=Path(path).with_suffix('.json')
    if meta.exists():
        record=read(meta);require(record['contract']==expected and sha(path)==record['sha256'],'Selector cache mismatch')
        return load_selector(path,device)
    xs=[];ys=[];ws=[];offsets=[0]
    for sid in sorted(train_ids):
        x=load_npz(feature_map[sid])['X'];d=scene_gains(root,sid)['D'].ravel()
        require(len(x)==len(d),'Action feature/label mismatch')
        xs.append(x);ys.append(d);ws.extend([1/len(d)]*len(d));offsets.append(offsets[-1]+len(d))
    x=np.concatenate(xs);y=np.concatenate(ys)/PROTOCOL['gain_scale_m'];w=np.asarray(ws);w/=w.sum()
    mean,std=norm_fit(x,w);xt=tensor((x-mean)/std,device);yt=tensor(y,device);wt=tensor(w,device)
    seed(torch);model=mlp(torch,PROTOCOL['selector_widths']).to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=PROTOCOL['selector_lr'],weight_decay=PROTOCOL['weight_decay'])
    zero=torch.zeros(1,device=device)
    targets=[torch.softmax(torch.cat([zero,yt[a:b]]),dim=0) for a,b in zip(offsets[:-1],offsets[1:])]
    start=time.perf_counter()
    for epoch in range(epochs):
        model.train();opt.zero_grad(set_to_none=True);pred=model(xt).squeeze(1)
        reg=(torch.nn.functional.smooth_l1_loss(pred,yt,reduction='none')*wt).sum()
        ranking=[]
        for (a,b),q in zip(zip(offsets[:-1],offsets[1:]),targets):
            ranking.append(-(q*torch.log_softmax(torch.cat([zero,pred[a:b]]),dim=0)).sum())
        loss=reg+PROTOCOL['ranking_weight']*torch.stack(ranking).mean()
        require(torch.isfinite(loss),'Nonfinite selector loss')
        loss.backward();torch.nn.utils.clip_grad_norm_(model.parameters(),5.);opt.step()
    save_state(path,dict(model=model.cpu().state_dict(),mean=torch.from_numpy(mean),std=torch.from_numpy(std)))
    write(meta,dict(contract=expected,sha256=sha(path),training_actions=len(x),final_training_loss=float(loss.detach()),
                   elapsed_s=time.perf_counter()-start))
    return load_selector(path,device)

def load_selector(path,device):
    import torch
    state=torch.load(path,map_location=device,weights_only=True)
    model=mlp(torch,PROTOCOL['selector_widths']).to(device);model.load_state_dict(state['model']);model.eval()
    return dict(model=model,mean=state['mean'],std=state['std'],device=device)

def selector_predict(bundle, x):
    import torch
    with torch.no_grad():
        xt=tensor(x,bundle['device'])
        return (bundle['model']((xt-bundle['mean'])/bundle['std']).squeeze(1)*PROTOCOL['gain_scale_m']).cpu().numpy()

def deploy_select(motion, selector, inputs, arm):
    # Intentionally takes no scene ID, GT future, gains, or filesystem path.
    future=motion_predict(motion,inputs) if arm=='skill' else cv_predictions(inputs)
    x=selection_features(inputs,future,static=arm=='history')
    pred=selector_predict(selector,x)
    chosen,subset=action(pred,len(inputs['pool']))
    return chosen,subset,pred
