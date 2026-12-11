from pathlib import Path
from p14_common import CASES

def make_roles(cfg,binding):
    if cfg['p14']['case'] not in CASES[:-1]:
        raise ValueError('unexpected role case')
    import fixture_distinct_scorers as fixture
    fixture.HERE=Path(__file__).parent/'amendment04'
    fixture.TASK=fixture.WORKSPACE=Path(__file__).parent
    roles=fixture.MemoryRoles(cfg,binding)
    roles.synthetic=True
    return roles
