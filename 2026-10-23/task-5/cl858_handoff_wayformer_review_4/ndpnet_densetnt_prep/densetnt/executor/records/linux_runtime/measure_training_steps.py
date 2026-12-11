"""Time one warm-up and four actual DenseTNT optimizer steps on the accepted shard."""
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import sys
import time

base = Path("/home/thsxw/ndpnet_densetnt_dense_linux_20261202")
run = base/"run02"
formal=run/"densetnt/formal"
card="GPU-911e7491-9515-5b40-860a-2a3e24c60be8"
active=subprocess.check_output(["nvidia-smi","--query-compute-apps=gpu_uuid","--format=csv,noheader"],text=True)
if card in active.splitlines():
    raise RuntimeError("GPU 1 is occupied")
for k in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR","CUDA_CACHE_PATH","TORCH_HOME"):
    os.environ[k]=str(run)
os.environ.update(CUDA_VISIBLE_DEVICES=card,PYTHONDONTWRITEBYTECODE="1",MPLBACKEND="Agg")
sys.path[:0]=[str(formal),str(formal/"native"),str(run/"shared")]
from womd_dense import OrderedTrainingSet, VectorNet, keep_examples, model_args
import numpy as np
import torch

batch_size = 16
steps = 5
seed=20261006
selection=Path("/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/shards/00008.json")
source=Path("/home/thsxw/labdrive_home/ndpnet_densetnt_womd_train_20261202/membership_v1/order_20261006.jsonl")
ids=set(tuple(x) for x in json.loads(selection.read_bytes())["selected_ids"])
rows=[]
with source.open("rb") as f:
    for line in f:
        row=json.loads(line)
        if row["root_id"]=="training-00008" and (row["scenario_id"],str(row["center_objects_id"])) in ids:
            rows.append(line)
            if len(rows)==steps*batch_size:
                break
assert len(rows)==steps*batch_size
order=run/"short_order_20261006.jsonl"
order.write_bytes(b"".join(rows))
dataset=OrderedTrainingSet(base/"cache",order)
loader=iter(torch.utils.data.DataLoader(dataset,batch_size=batch_size,shuffle=False,num_workers=0,collate_fn=keep_examples,
                                        generator=torch.Generator().manual_seed(seed)))
config=model_args(run)
random.seed(seed)
np.random.seed(seed)
torch.manual_seed(seed)
device=torch.device("cuda")
model=VectorNet(config).to(device)
optimizer=torch.optim.Adam(model.parameters(),lr=config.learning_rate)
torch.cuda.synchronize()
torch.cuda.reset_peak_memory_stats()
for step in range(steps):
    start=time.perf_counter()
    batch=next(loader)
    loaded=time.perf_counter()
    optimizer.zero_grad(set_to_none=True)
    loss,_,_=model(batch,device)
    loss.backward()
    optimizer.step()
    torch.cuda.synchronize()
    end=time.perf_counter()
    assert torch.isfinite(loss).item()
    print("STEP",json.dumps(dict(step=step+1,batch=len(batch),loss=loss.item(),load_s=loaded-start,
          compute_s=end-loaded,wall_s=end-start,matrix_rows=sum(x["matrix"].shape[0] for x in batch))),flush=True)
print("SHORT",json.dumps(dict(batch=batch_size,steps=steps,order_sha256=hashlib.sha256(order.read_bytes()).hexdigest(),
      peak_alloc_bytes=torch.cuda.max_memory_allocated(),peak_reserved_bytes=torch.cuda.max_memory_reserved())),flush=True)
