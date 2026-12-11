import hashlib
import json
from pathlib import Path, PurePosixPath


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    allow_nan=False).encode()).hexdigest()


def signed(value):
    require('signature' not in value, 'Already signed')
    return dict(value, signature=digest(value))


def checked(value):
    require(value.get('signature') == digest({k: v for k, v in value.items()
                                            if k != 'signature'}), 'JSON signature mismatch')
    return value


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
    tmp.replace(path)


def relative_path(root, name):
    p = PurePosixPath(name)
    require('\\' not in name and ':' not in name and not p.is_absolute()
            and name == p.as_posix() and p.parts and all(x not in ('..', '.') for x in p.parts),
            'Unsafe relative path: ' + name)
    result = Path(root).joinpath(*p.parts).resolve()
    require(Path(root).resolve() in result.parents, 'Path escapes root')
    return result


def array_record(value):
    import numpy as np
    a = np.asarray(value)
    require(a.dtype.kind == 'f' and a.dtype.itemsize in (4, 8) and np.isfinite(a).all(),
            'Invalid numeric sample')
    a = np.ascontiguousarray(a)
    header = dict(shape=list(a.shape), dtype=a.dtype.str)
    return dict(header, sha256=hashlib.sha256(digest(header).encode() + a.tobytes()).hexdigest())


def code_hashes():
    root = Path(__file__).parent
    return {p.relative_to(root).as_posix(): sha(p) for p in sorted(root.rglob('*'))
            if p.is_file() and (p.suffix == '.py' or p.name in ('reference.json', 'run_two_seeds.sh', 'run_extension.sh'))
            and 'tests' not in p.parts and '__pycache__' not in p.parts}


def fresh_output(path, protected):
    path = Path(path).expanduser().resolve()
    for item in protected:
        item = Path(item).expanduser().resolve()
        require(path != item and path not in item.parents and item not in path.parents,
                'Output overlaps input: ' + str(item))
    require(not path.exists(), 'Output already exists; choose a new version: ' + str(path))
    path.mkdir(parents=True)
    return path
