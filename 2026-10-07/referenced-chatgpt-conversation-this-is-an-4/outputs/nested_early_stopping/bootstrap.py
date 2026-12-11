from pathlib import Path
import sys,os
os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['OMP_WAIT_POLICY']='PASSIVE';os.environ['KMP_BLOCKTIME']='0'
HERE=Path(__file__).absolute().parent;WORKSPACE=HERE.parents[1]
sys.path.insert(0,str(WORKSPACE/'outputs/objective_ablation'))
from local_support import config,panel,feature,verified_gain,SNAPSHOT
from cross_backbone.common import read,write,sha,digest,save_npz,load_npz,commit,verify_commit
sys.path.insert(0,str(WORKSPACE/'outputs/cross_backbone_validation/legacy'))
from skill_context_selector_v2.motion import fit,predict
from cross_backbone.features import build184,recover_future16
from cross_backbone.frontend import native_descriptors
ASSETS=WORKSPACE/'work/nested_assets'
def motion_config():
    c=read(ASSETS/'motion_protocol.json');original=c['signature']
    c['model']['vae_weights']=str(ASSETS/'vae_weights.pt');c['model']['z_stats']=str(ASSETS/'z_stats.pt')
    assert sha(c['model']['vae_weights'])==c['vae_sha256'] and sha(c['model']['z_stats'])==c['z_stats_sha256']
    c['signature']=digest(dict(original_protocol=original,runtime='torch2.7.1CPU',protocol=c['protocol']))
    return c
