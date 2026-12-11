# CL286_RESTORE_SEQUENCE_BEGIN
import hashlib, json, os, re, shutil, stat, sys
from pathlib import Path, PurePosixPath

CANONICAL_TASK = (r'D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution' if os.name == 'nt'
                  else '/home/thsxw/cl131/cl286_noise_controls_execution')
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

require(len(sys.argv) == 3, 'task installation-ID required')
tag = sys.argv[2]
history = tag_path(tag)
require(present(history) is not None, 'installation history missing')
plan_path = safe(history / 'ORIGINAL_STATE.json')
if present(plan_path) is None:
    # No stage/rename can precede publication of ORIGINAL_STATE.
    require(all(p.name == 'ORIGINAL_STATE.json.writing' for p in history.iterdir()), 'missing original inventory')
    print(json.dumps(dict(restored=True, no_installation_started=True)))
    sys.exit(0)
plan = json.loads(plan_path.read_bytes())
require(plan['version'] == 1 and plan['task_root'] == str(task) and plan['installation_id'] == tag, 'wrong original inventory')
require(set(plan['before']) == set(NAMES) == set(plan['new']), 'wrong target set')
before = plan['before']
journal_path = safe(history / 'JOURNAL.json')
if present(journal_path) is None:
    # Staging was interrupted. No production rename is possible before durable JOURNAL.
    require({n: snapshot(task / n) for n in NAMES} == before, 'unjournaled production change')
    journal = dict(plan, phase='staging_interrupted', intent=None,
                   targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
else:
    journal = json.loads(journal_path.read_bytes())
    require(all(journal[k] == plan[k] for k in plan), 'journal/inventory mismatch')
    require(set(journal['targets']) == set(NAMES), 'journal target set')

# Validate every path/tree before restore mutations; reconcile an interrupted rename
# from the actual archive/target locations, not just the last committed boolean.
for name in NAMES:
    archived = safe(history / 'originals' / name)
    actual = snapshot(archived)
    target_state = snapshot(task / name)
    snapshot(history / 'interrupted_new' / name)
    if actual['exists']:
        require(before[name]['exists'] and actual == before[name], 'original archive differs: ' + name)
    elif before[name]['exists']:
        require(target_state == before[name], 'original absent from both places: ' + name)
    if actual['exists'] or not before[name]['exists']:
        require(not (target_state['exists'] and present(history / 'interrupted_new' / name) is not None), 'preserved-new destination occupied')
if journal['phase'] == 'restored':
    require({n: snapshot(task / n) for n in NAMES} == before, 'restored state changed')
    print(json.dumps(dict(restored=True, already_restored=True)))
    sys.exit(0)
safe(history / 'interrupted_new').mkdir(exist_ok=True)
journal.update(phase='restoring', intent=None)
durable(journal_path, journal)
for name in NAMES:
    target = safe(task / name)
    archived = safe(history / 'originals' / name)
    preserved = safe(history / 'interrupted_new' / name)
    has_original = present(archived) is not None
    if has_original or not before[name]['exists']:
        if present(target) is not None:
            journal['intent'] = dict(action='preserve_new', target=name)
            durable(journal_path, journal)
            target.rename(preserved)
            journal['targets'][name]['moved_in'] = False
            journal['intent'] = None
            durable(journal_path, journal)
        if has_original:
            journal['intent'] = dict(action='restore_original', target=name)
            durable(journal_path, journal)
            archived.rename(target)
            journal['targets'][name]['moved_out'] = False
            journal['intent'] = None
            durable(journal_path, journal)
    require(snapshot(target) == before[name], 'restored bytes differ: ' + name)
    journal['targets'][name].update(moved_out=False, moved_in=False, restored=True)
    durable(journal_path, journal)
require({n: snapshot(task / n) for n in NAMES} == before, 'final restored state differs')
durable(history / 'RESTORED_FILES.json', dict(restored=before, original_inventory_sha256=sha(plan_path)))
journal.update(phase='restored', intent=None)
durable(journal_path, journal)
print(json.dumps(dict(restored=True, record=str(history / 'RESTORED_FILES.json'))))
# CL286_RESTORE_SEQUENCE_END
