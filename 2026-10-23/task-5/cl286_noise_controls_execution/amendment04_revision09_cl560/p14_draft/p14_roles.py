"""Full-scale cyclic synthetic teacher; production prediction and role methods retained."""
from pathlib import Path
from types import SimpleNamespace
import json,sys
from cl286_roles import Roles
from cl286_preflight import synthetic_pair
class FullRoles(Roles):
    def __init__(self,cfg,binding):
        super().__init__(cfg,binding)
        self.synthetic=True;self.output_data=Path(cfg['paths']['data']);self.data=Path(cfg['p14']['prediction_data']);self.target_seed=None
        outer=self
        class Teacher:
            def __init__(inner,split,h5_path,cache,purpose='scoring',unlock=None):
                if (split,h5_path,cache,purpose)!=(cfg['split'],outer.paths['h5'],outer.cache,'scoring'):raise ValueError('teacher arguments differ')
                if outer.target_seed is None:raise ValueError('target seed not selected')
                inner.seed=outer.target_seed;inner.gate=outer.common.check_split(split,purpose,unlock);inner.f=SimpleNamespace(close=lambda:None)
            def synthetic_identity(inner):return cfg['h5_sha256']
            def get(inner,wid):return synthetic_pair(outer,inner.seed,wid)
        self.factory=Teacher
    def open_args(self,seed):
        self.target_seed=seed;return super().open_args(seed)
    def search(self,seed,access,windows):
        self.target_seed=seed;return super().search(seed,access,windows)
    def score(self,seed,epsilon,access):
        self.target_seed=seed;return super().score(seed,epsilon,access)
    def describe(self,seed,epsilon,access):
        self.target_seed=seed;return super().describe(seed,epsilon,access)
def make_roles(cfg,binding):
    if cfg['p14']['case']=='N':return FullRoles(cfg,binding)
    import fixture_distinct_scorers as F
    F.HERE=Path(__file__).parent/'amendment04';F.TASK=Path(__file__).parent;F.WORKSPACE=Path(__file__).parent
    roles=F.MemoryRoles(cfg,binding);roles.synthetic=True
    return roles
