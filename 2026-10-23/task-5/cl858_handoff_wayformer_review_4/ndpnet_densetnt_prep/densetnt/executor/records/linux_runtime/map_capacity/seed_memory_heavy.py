"""Measure the eight physical minibatches surrounding this seed's heaviest compressed-input batch."""
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import sys
import time

run=Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202/run03")
cache=Path("/mnt/renegade/ndpnet_densetnt_dense_packs_20261202")
cohort=Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final")
card="GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
active=subprocess.check_output(["nvidia-smi","--query-compute-apps=gpu_uuid","--format=csv,noheader"],text=True)
if card in active.splitlines():
    raise RuntimeError("GPU 1 is occupied")
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR","CUDA_CACHE_PATH","TORCH_HOME"):
    os.environ[key]=str(run)
os.environ.update(CUDA_VISIBLE_DEVICES=card,MPLBACKEND="Agg",PYTHONDONTWRITEBYTECODE="1")
formal=run/"densetnt/formal"
sys.path[:0]=[str(formal),str(formal/"native"),str(run/"shared")]
from womd_dense import OrderedTrainingSet,VectorNet,keep_examples,model_args
import numpy as np
import torch

seed=int(sys.argv[1])
assert seed in (20261006,20261007,20261008)
order=cohort/("order_"+str(seed)+".jsonl")
dataset=OrderedTrainingSet(cache,order)
selected=json.loads((run/"seed_heavy_windows.json").read_bytes())[str(seed)]
start_row=selected["start"]
stop_row=selected["stop"]
assert 0<=start_row<=16*selected["heaviest_batch"]<stop_row<=len(dataset)
window=torch.utils.data.Subset(dataset,range(start_row,stop_row))
args=model_args(run)
random.seed(seed)
np.random.seed(seed)
torch.manual_seed(seed)
device=torch.device("cuda")
torch.cuda.synchronize()
torch.cuda.reset_peak_memory_stats()
loader=iter(torch.utils.data.DataLoader(window,batch_size=16,shuffle=False,num_workers=0,collate_fn=keep_examples,
                                        generator=torch.Generator().manual_seed(seed)))
model=VectorNet(args).to(device)
optimizer=torch.optim.Adam(model.parameters(),lr=args.learning_rate)
start=time.monotonic()
losses=[]
for i in range(8):
    batch=next(loader)
    assert len(batch)==16
    optimizer.zero_grad(set_to_none=True)
    loss,_,_=model(batch,device)
    loss.backward()
    optimizer.step()
    losses.append(loss.item())
torch.cuda.synchronize()
assert np.isfinite(losses).all() and optimizer.state
print("SEED_MEMORY",json.dumps(dict(seed=seed,card=card,name=torch.cuda.get_device_name(0),members=len(dataset),
      order_sha256=hashlib.sha256(order.read_bytes()).hexdigest(),start_row=start_row,stop_exclusive=stop_row,heaviest_batch=selected["heaviest_batch"],compressed_bytes=selected["compressed_bytes"],first_key=dataset.rows[start_row],last_key=dataset.rows[stop_row-1],
      input_shards=len({x[0] for x in dataset.rows[start_row:stop_row]}),batches=8,batch_size=16,rows=128,
      allocated=torch.cuda.max_memory_allocated(),reserved=torch.cuda.max_memory_reserved(),
      losses=losses,wall_s=time.monotonic()-start,oom=False)),flush=True)
