"""CL562 small synthetic teacher only; no full-scale teacher or prediction root."""
from pathlib import Path
def make_roles(cfg,binding):
    if cfg['p14']['case'] not in ('F1','F2'):raise ValueError('N not authorized')
    import fixture_distinct_scorers as F
    F.HERE=Path(__file__).parent/'amendment04';F.TASK=Path(__file__).parent;F.WORKSPACE=Path(__file__).parent
    roles=F.MemoryRoles(cfg,binding);roles.synthetic=True
    return roles
