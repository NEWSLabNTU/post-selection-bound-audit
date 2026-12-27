"""Separate synthetic CPU-only checkpoint factory inside the empty sandbox."""
import sys,io,json,os,hashlib
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from cl131 import model_adapter as ma
from cl1307_hp_heldout import weights
import torch
from omegaconf import OmegaConf
assert not os.environ['CUDA_VISIBLE_DEVICES']
torch.set_float32_matmul_precision('highest')
torch.backends.cudnn.deterministic=True
torch.backends.cudnn.benchmark=False
torch.use_deterministic_algorithms(True,warn_only=False)
mod=ma.install_unitraj(weights.TREE,json.loads((Path(sys.argv[1])/'bound_seed2.json').read_bytes()))
base=OmegaConf.load(weights.TREE+'/unitraj/configs/config.yaml')
method=OmegaConf.load(weights.TREE+'/unitraj/configs/method/autobot.yaml')
OmegaConf.set_struct(base,False)
base.method=method
cfg=OmegaConf.merge(base,method)
for seed in range(20261006,20261009):
 assert weights.digest(OmegaConf.to_yaml(cfg).encode())==weights.PINS[seed]['config']
 torch.manual_seed(seed)
 obj=mod.AutoBotEgo(config=cfg)
 meta=dict(run_id='SYNTHETIC_ONLY',epoch_completed=100,global_step=0)
 p=Path(sys.argv[2])/str(seed)
 with p.open('xb') as dst:torch.save(dict(state_dict=obj.state_dict(),cl89_meta=meta),dst)
 p.chmod(0o400)
print('synthetic random CPU fixture x3',flush=True)
