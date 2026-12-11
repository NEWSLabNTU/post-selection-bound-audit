require(len(sys.argv) == 9, 'task release tree ID inputs manifest freeze bindings required')
release = lexical(sys.argv[2]).resolve(strict=True)
tree = lexical(sys.argv[3]).resolve(strict=True)
safe(release); safe(tree)
require(release == task / 'amendment04_release_reviewed_01', 'unexpected reviewed release root')
require(tree == task / 'amendment04_release_verify_01', 'unexpected verified tree root')
tag, inputs_sha, manifest_sha, freeze_sha, bindings_sha = sys.argv[4:9]
require(all(re.fullmatch(r'[0-9a-f]{64}', v) for v in (inputs_sha, manifest_sha, freeze_sha, bindings_sha)), 'dispatch SHA required')
history = tag_path(tag)
require(present(history) is None, 'installation ID already exists; restore it before using a new ID')
history_root = safe(task / 'installation_history')
if present(history_root) is not None:
    for old in history_root.iterdir():
        safe(old)
        plan_path = safe(old / 'ORIGINAL_STATE.json')
        if present(plan_path) is not None:
            journal_path = safe(old / 'JOURNAL.json')
            require(present(journal_path) is not None, 'unfinished installation: ' + old.name)
            prior = json.loads(journal_path.read_bytes())
            require(prior.get('phase') in ('installed', 'restored'), 'restore unfinished installation: ' + old.name)

# All source, digest, target and tool guards finish before any mutation.
require(sha(release / 'RELEASE_INPUTS.json') == inputs_sha, 'release inputs SHA')
inputs = json.loads((release / 'RELEASE_INPUTS.json').read_bytes())
members = inputs['members']
require(isinstance(members, dict) and members, 'empty members')
for name, digest in members.items():
    parts = PurePosixPath(name).parts
    require(parts and parts[0] in NAMES[:2] and len(parts) > 1 and '..' not in parts
            and '\\' not in name and ':' not in name and not name.startswith('/')
            and PurePosixPath(name).as_posix() == name, 'invalid member')
    require(re.fullmatch(r'[0-9a-f]{64}', digest), 'invalid member SHA')
require(members.get('amendment04/manifest.json') == manifest_sha, 'manifest member SHA')
require(inputs['freeze_identity']['manifest_sha256'] == manifest_sha, 'manifest identity SHA')
new = {}
observed = {}
for name in NAMES[:2]:
    new[name] = snapshot(tree / name)
    require(new[name].get('kind') == 'directory', 'missing package tree')
    observed.update({name + '/' + k: v for k, v in new[name]['files'].items()})
require(observed == members, 'verified member set/bytes differ')
require(sha(release / 'manifest.json') == manifest_sha, 'release manifest SHA')
roots = dict(zip(NAMES[2:], (freeze_sha, bindings_sha, inputs['freeze_identity']['package_sha256'], inputs_sha)))
for name, digest in roots.items():
    new[name] = snapshot(release / name)
    require(new[name] == dict(exists=True, kind='file', sha256=digest), 'root file SHA: ' + name)
before = {name: snapshot(task / name) for name in NAMES}
stable = safe(task / 'release_tools' / 'verify_release_revision01.py')
source_tool = stable if present(stable) is not None else safe(task / 'amendment04/tests/verify_release_revision01.py')
require(snapshot(source_tool) == dict(exists=True, kind='file', sha256=VERIFIER_SHA), 'reviewed verifier SHA differs')
for name in NAMES:
    for folder in ('staging', 'originals', 'interrupted_new'):
        safe(history / folder / name)

history.mkdir(parents=True)
plan = dict(version=1, task_root=str(task), installation_id=tag, before=before, new=new)
# This immutable pre-staging inventory permits recovery if staging dies before JOURNAL exists.
durable(history / 'ORIGINAL_STATE.json', plan)
stage = safe(history / 'staging'); stage.mkdir()
for name in NAMES:
    destination = safe(stage / name)
    if name in NAMES[:2]:
        shutil.copytree(tree / name, destination)
    else:
        shutil.copyfile(release / name, destination)
    require(snapshot(destination) == new[name], 'staged bytes differ: ' + name)
    sync_files(destination)
require({name: snapshot(task / name) for name in NAMES} == before, 'production changed while staging')
if present(stable) is None:
    temporary_tool = safe(history / 'reviewed_verifier.py')
    shutil.copyfile(source_tool, temporary_tool)
    require(sha(temporary_tool) == VERIFIER_SHA, 'copied verifier SHA')
    sync_files(temporary_tool)
(history / 'originals').mkdir()
(history / 'interrupted_new').mkdir()
journal = dict(plan, phase='staged', intent=None,
               targets={n: dict(moved_out=False, moved_in=False, restored=False) for n in NAMES})
durable(history / 'JOURNAL.json', journal)
if present(stable) is None:
    stable.parent.mkdir(parents=True, exist_ok=True)
    # Windows rename refuses to overwrite an existing destination.
    os.rename(temporary_tool, stable)
require(sha(stable) == VERIFIER_SHA, 'stable verifier SHA')
for name in NAMES:
    target = safe(task / name)
    archived = safe(history / 'originals' / name)
    require(snapshot(target) == before[name], 'target changed before rename: ' + name)
    if before[name]['exists']:
        journal.update(phase='installing', intent=dict(action='move_out', target=name))
        durable(history / 'JOURNAL.json', journal)
        target.rename(archived)
        journal['targets'][name]['moved_out'] = True
        journal['intent'] = None
        durable(history / 'JOURNAL.json', journal)
        require(snapshot(archived) == before[name], 'archived bytes differ')
    journal.update(phase='installing', intent=dict(action='move_in', target=name))
    durable(history / 'JOURNAL.json', journal)
    safe(stage / name).rename(target)
    journal['targets'][name]['moved_in'] = True
    journal['intent'] = None
    durable(history / 'JOURNAL.json', journal)
    require(snapshot(target) == new[name], 'installed bytes differ')
require({name: snapshot(task / name) for name in NAMES} == new, 'installed set/bytes differ')
durable(history / 'INSTALLED_FILES.json', dict(task_root=str(task), verified_members=members,
        root_files=roots, preserved_before=before, installed=new, verifier_sha256=sha(stable)))
journal.update(phase='installed', intent=None)
durable(history / 'JOURNAL.json', journal)
print(json.dumps(dict(installed=True, record=str(history / 'INSTALLED_FILES.json'))))
