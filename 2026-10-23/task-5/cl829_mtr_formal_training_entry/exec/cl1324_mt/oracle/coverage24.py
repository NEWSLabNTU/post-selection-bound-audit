"""Factory for the authenticated CL1324 E9 numeric package only."""
from hashlib import sha256
from importlib import import_module
from pathlib import Path

PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
MAIN='ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c'
SERIES='3414480367a108bb27e4ff2c5111b0ac9a81e6e6c9fd1a5dde1409acb3334bdd'
CHECK='a9f957dba7358697c9b391a017ddc11d0db174e370ab5e54d67a976db588a8f7'

def create(main,series):
    # Parent authenticates FILES.json and the entire numeric tree before imports.
    if not series.__package__ or series.PLAN!=PLAN:
        raise ValueError('E9 series package')
    src=Path(series.__file__).resolve(strict=True)
    peer=src.with_name('orthogonal19.py')
    for path,pin in ((src,SERIES),(peer,CHECK),(Path(main.__file__),MAIN)):
        if path.is_symlink() or sha256(path.read_bytes()).hexdigest()!=pin:
            raise ValueError('E9 code identity')
    mod=import_module('.orthogonal19',series.__package__)
    if Path(mod.__file__).resolve(strict=True)!=peer:
        raise ValueError('E9 checker origin')
    return mod.Coverage(main)
