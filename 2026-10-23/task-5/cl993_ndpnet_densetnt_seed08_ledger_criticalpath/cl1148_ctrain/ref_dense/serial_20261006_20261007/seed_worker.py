"""Execute the unchanged formal train entry and record its first completed Adam step."""
import datetime
import hashlib
import json
import os
from pathlib import Path
import runpy
import sys

local=Path(__file__).resolve().parent
sys.path.insert(0,str(local))
from seed_preflight import base, cache, card, check_card, cohort, formal, launch

stage=sys.argv[1]
seed=int(sys.argv[2])
if seed not in (20261006,20261007):
    raise ValueError(seed)
if stage not in ("formal","rehearsal","rehearsal-resume"):
    raise ValueError(stage)
check_card()
work=stage.split("-")[0]
for key in ("HOME","MPLCONFIGDIR","XDG_CACHE_HOME","TMPDIR","CUDA_CACHE_PATH","TORCH_HOME"):
    os.environ[key]=str(launch/"runtime_cache")
os.environ.update(CUDA_VISIBLE_DEVICES=card,OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",
                  MPLBACKEND="Agg",PYTHONDONTWRITEBYTECODE="1",PYTHONNOUSERSITE="1")
import torch
from torch.optim.optimizer import register_optimizer_step_post_hook

def event(label,values):
    print(label,json.dumps(dict(time=datetime.datetime.now().astimezone().isoformat(),pid=os.getpid(),**values)),flush=True)

def first_adam_step(optimizer,args,kwargs):
    states=[s for s in optimizer.state.values() if "step" in s and "exp_avg" in s and "exp_avg_sq" in s]
    if not isinstance(optimizer,torch.optim.Adam) or not states:
        raise RuntimeError("expected a populated Adam step")
    tensor=next(s["exp_avg"] for s in states if s["exp_avg"].is_floating_point() and torch.count_nonzero(s["exp_avg"]).item())
    torch.cuda.synchronize()
    event("FIRST_ADAM_UPDATE",dict(seed=seed,uuid=card,step=states[0]["step"].item(),
          parameter_states=len(states),device=str(tensor.device),finite_sample=bool(torch.isfinite(tensor).all().item()),
          stage=stage))
    handle.remove()

handle=register_optimizer_step_post_hook(first_adam_step)
entry=formal/"womd_dense.py"
sys.path.insert(0,str(formal))
sys.argv=[str(entry),"train","--cache",str(cache),"--cohort",str(cohort/"final" if work=="formal" else launch/"one_center"),
          "--output",str(launch/(work+"_"+str(seed))),"--seed",str(seed),"--batch-size","16","--workers","0"]
if stage=="rehearsal-resume":
    sys.argv.append("--resume")
event("NATIVE_ENTRY",dict(command=sys.argv,source_sha256=hashlib.sha256(entry.read_bytes()).hexdigest(),
      wrapper_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),torch=torch.__version__,
      cuda=torch.version.cuda,uuid=card,stage=stage))
runpy.run_path(str(entry),run_name="__main__")
event("COMPLETE",dict(stage=stage))
