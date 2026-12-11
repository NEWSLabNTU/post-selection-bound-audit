import hashlib, json, os, re, shutil, stat, sys
from pathlib import Path, PurePosixPath

CANONICAL_TASK = r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution'
VERIFIER_SHA = 'a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4'
NAMES = ['amendment04', 'amendment04_authority', 'CODE_FREEZE_CL286_AMENDMENT_04.md',
         'BINDINGS_CL286_TRUTH_v3.json', 'amendment04_deploy.tar', 'RELEASE_INPUTS.json']

def require(ok, message):
    if not ok:
        raise ValueError(message)

def lexical(value):
    path = Path(value)
    require(path.is_absolute() and '..' not in path.parts, 'absolute lexical path required: ' + str(path))
    for part in list(reversed(path.parents)) + [path]:
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        require(not (getattr(info, 'st_file_attributes', 0) & 1024) and not stat.S_ISLNK(info.st_mode),
                'reparse entry: ' + str(part))
    return path

raw_task = lexical(sys.argv[1])
canonical = lexical(CANONICAL_TASK).resolve(strict=True)
task = raw_task.resolve(strict=True)
require(task == canonical and task.is_dir(), 'noncanonical task root')
pending = task / 'access_log_pending'

def safe(value):
    path = lexical(value)
    resolved = path.resolve(strict=False)
    require(resolved != task and resolved.is_relative_to(task), 'outside task: ' + str(path))
    require(resolved != pending and not resolved.is_relative_to(pending), 'pending destination forbidden')
    return path

def present(path):
    safe(path)
    try:
        return path.lstat()
    except FileNotFoundError:
        return None

def sha(path):
    safe(path)
    return hashlib.sha256(path.read_bytes()).hexdigest()

def snapshot(path):
    info = present(path)
    if info is None:
        return dict(exists=False)
    if stat.S_ISREG(info.st_mode):
        return dict(exists=True, kind='file', sha256=sha(path))
    require(stat.S_ISDIR(info.st_mode), 'not a regular target: ' + str(path))
    files, directories = {}, []
    def walk(directory):
        for child in sorted(directory.iterdir()):
            item = present(child)
            require(item is not None, 'entry disappeared')
            relative = child.relative_to(path).as_posix()
            if stat.S_ISDIR(item.st_mode):
                directories.append(relative)
                walk(child)
            else:
                require(stat.S_ISREG(item.st_mode), 'not a regular file')
                files[relative] = sha(child)
    walk(path)
    return dict(exists=True, kind='directory', files=files, directories=sorted(directories))

def durable(path, value):
    safe(path)
    temporary = safe(path.with_name(path.name + '.writing'))
    with temporary.open('wb') as stream:
        stream.write((json.dumps(value, sort_keys=True, indent=2) + '\n').encode('utf-8'))
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)

def sync_files(path):
    state = snapshot(path)
    paths = [path] if state['kind'] == 'file' else [path / name for name in state['files']]
    for member in paths:
        with safe(member).open('r+b') as stream:
            os.fsync(stream.fileno())

def tag_path(tag):
    require(re.fullmatch(r'[A-Za-z0-9_-]+', tag), 'invalid installation ID')
    return safe(task / 'installation_history' / tag)
