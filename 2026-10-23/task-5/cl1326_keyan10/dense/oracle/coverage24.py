"""Factory for the authenticated CL1324 E9 numeric package only."""
from hashlib import sha256
from importlib import import_module
from pathlib import Path

PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
MAIN='ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c'
SERIES='e0439e4fe7200d34817843cfc2e3d305649284162f951f98ffa5070215e8e4b3'
CHECK='8a378fce97a758286a3f9bbf9635a975b0114d8d64fa38505623cefbcc643a7d'
CAPTURE='c78f5bc07dd2cfdc42d5ab45852a325f11525dfffb35f1451ca7bb53a32cc778'

def create(main,series):
    # Parent authenticates FILES.json and the entire numeric tree before imports.
    if not series.__package__ or series.PLAN!=PLAN:
        raise ValueError('E9 series package')
    src=Path(series.__file__).resolve(strict=True)
    peer=src.with_name('orthogonal19.py')
    tap=src.with_name('capture19.py')
    for path,pin in ((src,SERIES),(peer,CHECK),(tap,CAPTURE),(Path(main.__file__),MAIN)):
        if path.is_symlink() or sha256(path.read_bytes()).hexdigest()!=pin:
            raise ValueError('E9 code identity')
    mod=import_module('.orthogonal19',series.__package__)
    capture=import_module('.capture19',series.__package__)
    if Path(capture.__file__).resolve(strict=True)!=tap or series.scoring is not capture.scoring:
        raise ValueError('E9 capture origin')
    if Path(mod.__file__).resolve(strict=True)!=peer:
        raise ValueError('E9 checker origin')
    return mod.Coverage(main)
