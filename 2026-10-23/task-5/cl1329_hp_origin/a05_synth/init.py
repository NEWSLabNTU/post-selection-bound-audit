def trial():
 import torch
 from omegaconf import OmegaConf
 torch.set_float32_matmul_precision('highest')
 torch.backends.cudnn.deterministic=True
 torch.backends.cudnn.benchmark=False
 torch.use_deterministic_algorithms(True,warn_only=False)
 print('deterministic ok',flush=True)
 mod=ma.install_unitraj(weights.TREE,json.loads((root/'bound_seed2.json').read_bytes()))
 base=OmegaConf.load(weights.TREE+'/unitraj/configs/config.yaml')
 method=OmegaConf.load(weights.TREE+'/unitraj/configs/method/autobot.yaml')
 OmegaConf.set_struct(base,False)
 base.method=method
 cfg=OmegaConf.merge(base,method)
 assert weights.digest(OmegaConf.to_yaml(cfg).encode())==weights.PINS[20261006]['config']
 torch.manual_seed(291205)
 model=mod.AutoBotEgo(config=cfg)
 print('model_init source/config PASS',flush=True)
 ad=ma.LabelFreeAutoBot(model,'cuda:0',{})
 n=2
 R=np.random.default_rng(291205)
 y,p=ad.forward(R.normal(size=(n,15,21,39)).astype('f4'),np.ones((n,15,21),bool),R.normal(size=(n,256,20,9)).astype('f4'),np.ones((n,256,20),bool),np.zeros(n,'i8'))
 assert y.shape==(n,6,60,5) and p.shape==(n,6) and np.isfinite(y).all() and np.isfinite(p).all()
 print('GPU _forward PASS',flush=True)
