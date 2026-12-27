"""Single checkpoint read after the authenticated CPU barrier and per-seed lease."""
import io
import json
import os
from cl1306_keyan10.auto.core.pair import need
from cl1307_hp_combo import combo
from .pins import PINS
from .sources import Once, RUN, digest, weight_path

TREE = '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch'
BOUND = 'f8ef0dcbeb9ed7c8e9edf39d649e6940afca32f4212139b81ed92e97bcd1c0b6'


def load(site, modules, pin, header):
    seed = pin.seed
    p = PINS[seed]
    need(site.require_active_gpu0_lease(RUN,pin.grant,seed) is True)
    need(os.environ.get('CUDA_VISIBLE_DEVICES')=='0' and os.environ.get('CUBLAS_WORKSPACE_CONFIG')==':4096:8')
    # Bound code assets are supplied under the site's source manifest, not by scanning a tree.
    manifest = site.model_source_manifest()
    need(digest(manifest)==BOUND)
    bound = json.loads(manifest)
    need(site.attest_model_tree(TREE,bound) is True)
    import torch
    from omegaconf import OmegaConf
    ma = modules.MA
    need(ma.AUTOBOT_SHA256 == p['source'] and pin.checkpoint_sha256==p['checkpoint_sha256'])
    torch.set_float32_matmul_precision('highest')
    torch.backends.cudnn.deterministic = True
    torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(True,warn_only=False)
    mod = ma.install_unitraj(TREE,bound)
    need(site.check_loaded_model_code(mod,bound) is True)
    base = OmegaConf.load(os.path.join(TREE,'unitraj/configs/config.yaml'))
    method = OmegaConf.load(os.path.join(TREE,'unitraj/configs/method/autobot.yaml'))
    OmegaConf.set_struct(base,False)
    base.method = method
    cfg = OmegaConf.merge(base,method)
    fp = digest(OmegaConf.to_yaml(cfg).encode())
    need(fp==p['config']==pin.config_fingerprint)
    model = mod.AutoBotEgo(config=cfg)
    path = weight_path(seed)
    raw = Once(site, modules.COM, 'pair', seed).read('weight',path,p['checkpoint_sha256'])
    # Historical CL131 trusted checkpoint decoder, confined to the original digest.
    with io.BytesIO(raw) as stream:
        del raw
        ck = torch.load(stream,map_location='cpu',weights_only=False)
    meta = ck['cl89_meta']
    need(all(meta[k]==header[k] for k in ('epoch_completed','run_id','global_step')))
    missing,unexpected = model.load_state_dict(ck['state_dict'],strict=True)
    need(not missing and not unexpected)
    del ck
    info = dict(checkpoint_sha256=p['checkpoint_sha256'],checkpoint_path=path,
                epoch_completed=meta['epoch_completed'],run_id=meta['run_id'],global_step=meta['global_step'],
                autobot_sha256=ma.AUTOBOT_SHA256,matmul_precision='highest',deterministic=True,
                device='cuda:0',torch=torch.__version__,cuda=torch.version.cuda,
                cudnn=torch.backends.cudnn.version(),config_fingerprint=fp)
    need(site.accept_actual_runtime(seed,info,header) is True)
    ad = ma.LabelFreeAutoBot(model,'cuda:0',info)
    torch.set_num_threads(1)
    return combo.forward_adapter(ad,ma,pin,seed,site.grant)
