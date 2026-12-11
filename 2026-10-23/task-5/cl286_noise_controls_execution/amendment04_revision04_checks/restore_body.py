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
