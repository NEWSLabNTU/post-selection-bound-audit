def trial():
 import torch
 from omegaconf import OmegaConf
 print('torch',torch.__version__,flush=True)
 torch.set_float32_matmul_precision('highest')
 torch.backends.cudnn.deterministic=True
 torch.backends.cudnn.benchmark=False
 torch.use_deterministic_algorithms(True,warn_only=False)
 print('deterministic ok')
 mod=ma.install_unitraj(weights.TREE,json.loads((root/'bound_seed2.json').read_bytes()))
 print('source ok')
