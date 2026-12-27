"""P5B dataset setup only, in the already authorized seed worker.
No WF9 entry, cache writer, training, new enumeration or clearing of future fields.
"""
import json,sys,importlib
from pathlib import Path
from .cursor import need,sha,wire,checked,BUILD
def fixed(path,h):return checked(path.read_bytes(),h)
PY='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
EXE='181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
ROOT=Path('/mnt/evo/thsxw/womd_eval')
P5=ROOT/'wf_eval_inputs_cl1014/code'
CONVERTED=ROOT/'formal_v1/converted'
REPOS=Path('/mnt/evo/thsxw/unitraj_av2_v1/repos')
STAGE='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'
EXCLUDED='ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d'
WLIST='cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
MANIFEST='ad1f8ebe9d756245c3c0994f5dcf721dc937a1a3fdadf0ed2684660784bb1388'
SCENARIO={
 'scenarionet.common_utils':('ScenarioNet/scenarionet/common_utils.py','e5743911f4ca025e6b8c08bb900a3e5233ee0ac5fa5073c44bc457a38411d3e5'),
 'metadrive.scenario.utils':('MetaDrive/metadrive/scenario/utils.py','e959fe703397ae9889a4d37605d1cec1bdcb381acdaee2229748cdcf1caeab81'),
 'metadrive.scenario.scenario_description':('MetaDrive/metadrive/scenario/scenario_description.py','f4b440f479bd022e22f69f4dba19ba66d01d0559f1892147e18ec391ceacacdf')}
COPY=P5/'unitraj_copy'
COMMON=COPY/'unitraj/datasets/common_utils.py'

def dataset():
    need(sys.executable==PY and sys.version_info[:3]==(3,10,22))
    fixed(Path(PY),EXE)
    manifest=fixed(P5/'MANIFEST.sha256',MANIFEST)
    pins={name:h for h,name in (line.split() for line in manifest.decode().splitlines())}
    for name,h in pins.items():fixed(P5/name,h)
    for name,h in SCENARIO.values():fixed(REPOS/name,h)
    plan=json.loads(fixed(P5/'plan_B.json',pins['plan_B.json']))
    need(plan['window_count']==5858 and plan['window_list_sha256']==WLIST)
    need(plan['converted_root']==str(CONVERTED) and plan['config']==str(P5/'builder_config.json'))
    need(pins['builder_config.json']==plan['config_sha256'])
    cfg=json.loads(fixed(P5/'builder_config.json',plan['config_sha256']))
    need(cfg['only_train_on_ego'] is True)
    need(not any(x.split('.')[0] in ('unitraj','build_eval_wf_b','scalar_argsort','scenarionet','metadrive') for x in sys.modules))
    # Isolated interpreter ignores PYTHONPATH. Supply only the same two reviewed roots.
    sys.path[0:0]=[str(P5),str(REPOS/'MetaDrive'),str(REPOS/'ScenarioNet')]
    w=importlib.import_module('build_eval_wf_b')
    need(Path(w.__file__)==P5/'build_eval_wf_b.py' and w.PYTHON==PY and w.np.__version__=='2.2.6')
    base,cls,reader=w.import_dataset(COPY)
    w.install_scalar_argsort(base)
    from omegaconf import OmegaConf
    ds=cls.__new__(cls)
    ds.config,ds.is_validation,ds.starting_frame=OmegaConf.create(cfg),True,0
    ds.data_loaded_memory,ds.file_cache=[],{}
    need(Path(sys.modules['scalar_argsort'].__file__)==P5/'scalar_argsort.py')
    for mod,(name,h) in SCENARIO.items():
        need(Path(sys.modules[mod].__file__)==REPOS/name)
        fixed(REPOS/name,h)
    for mod,obj in tuple(sys.modules.items()):
        if mod.startswith('unitraj.') and getattr(obj,'__file__',None):
            path=Path(obj.__file__)
            need(path.is_relative_to(COPY))
            fixed(path,pins[path.relative_to(P5).as_posix()])
    need(cls.__name__=='WayformerDataset' and cls.__module__=='unitraj.datasets.wayformer_dataset')
    need(base.find_true_segments is base.common_utils.find_true_segments)
    need(Path(base.common_utils.__file__)==COMMON and reader is sys.modules['scenarionet.common_utils'].read_scenario)
    need(cls.process is base.BaseDataset.process and cls.preprocess is base.BaseDataset.preprocess)
    need(not sys.modules['torch'].cuda.is_initialized())
    build=sha(wire(dict(manifest=MANIFEST,reader=SCENARIO,exe=EXE,python='3.10.22',numpy='2.2.6',
                        cfg=plan['config_sha256'],transform='P5B scalar_argsort, validation, frame 0')))
    need(build==BUILD)
    return w,ds

