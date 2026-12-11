"""Derive the seed-20261008 (phase_b_s3) scripts from the r3 trio by exact, counted replacements.

Allowed differences (supplement 04 section 1 + user ruling 2026-11-20 00:5x, seed3/RULING_2026-11-20_seed3_config_bind.md):
  D1 seeds = (20261008,)            D2 run identity / output dir phase_b_s3
  D3 B0 = checks for 20261008 (PID 588710 gone; no third-seed-started check)
  D4 action-identity comparison target = phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl
  D5 seed-20261008 config binding from its own training config -> phase_b_s3/CONFIG_BIND_20261008.json
"""
import base64
import hashlib
import pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
WANT = {'forward_cl250_r3.py': 'c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21',
        'run_b_cl250_r3.py': 'c7fc06d84df95f54f41a1e421b42f17221a2373da39f04d5ff74ba108ed410c9',
        'deploy_phase_b_r3_241.sh': '4e1c9971532ce28ab530bd0f6cbb599aecf9358658c7ec745d83d376b8e25816'}


def read(name):
    data = (HERE/name).read_bytes()
    assert hashlib.sha256(data).hexdigest() == WANT[name], name
    assert b'\r' not in data
    return data.decode('utf-8')


def sub(text, old, new, count=1, tag=''):
    n = text.count(old)
    assert n == count, (tag, n, old[:80])
    return text.replace(old, new)


# ---------------- forward ----------------
f = read('forward_cl250_r3.py')
f = sub(f, "ROOT = DATA/'phase_b_r3'\n", "ROOT = DATA/'phase_b_s3'\n", tag='D2')
f = sub(f, "SEEDS = (20261006, 20261007)\n", "SEEDS = (20261008,)\n", tag='D1')
f = sub(f, """    if seed == SEEDS[1]:
        assert hashlib.sha256(contents).hexdigest() == sha256_file(ROOT/f'ledger_{SEEDS[0]}/ACTION_IDENTITIES.jsonl')
""", """    assert hashlib.sha256(contents).hexdigest() == sha256_file(DATA/'phase_b_r3/ledger_20261006/ACTION_IDENTITIES.jsonl')
""", tag='D4')
f = sub(f, "    cfg = load(DATA/'CONFIG_DIFF_CL250.json')['binds'][str(args.seed)]\n",
        "    cfg = load(ROOT/'CONFIG_BIND_20261008.json')['binds'][str(args.seed)]\n", tag='D5')

# ---------------- run_b ----------------
r = read('run_b_cl250_r3.py')
r = sub(r, "ROOT = DATA/'phase_b_r3'\n", "ROOT = DATA/'phase_b_s3'\n", tag='D2')
r = sub(r, "SEEDS = (20261006, 20261007)\nFLOOR = 70_000_000_000\n", """SEEDS = (20261008,)
FLOOR = 70_000_000_000
ENTRY_PID = 588710
PROC = Path('/proc')
CONFIG_SHA = '2b8fcfe822f1744482a4258a88d29b771952f7a00bffbf3221a96f3b6f683c61'
UNITRAJ = Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
INPUT_KEYS = {'max_num_agents': 15, 'past_len': 21, 'future_len': 60, 'remove_outliers': False}
CROSS_SEED_KEYS = {'seed', 'exp_name', 'devices', 'train_data_path', 'max_data_num', 'starting_frame', 'cache_path'}
TRAIN_TO_EVAL_KEYS = {'seed', 'exp_name', 'devices', 'train_data_path', 'max_data_num', 'val_data_path',
                      'starting_frame', 'only_train_on_ego', 'cache_path'}
""", tag='D1/D3/D5')

BIND = '''

def entry_running():
    # PID 588710 counts as alive only while it is still this run's train_entry.py (241 reuses PIDs quickly)
    try:
        args = (PROC/str(ENTRY_PID)/'cmdline').read_bytes().replace(b'\\0', b' ').decode(errors='replace')
    except (PermissionError, FileNotFoundError, ProcessLookupError):
        return False
    return 'train_entry.py' in args and 'womd-s20261008-v2' in args


def differences(left, right):
    return {k: dict(training=left.get(k), evaluation=right.get(k))
            for k in sorted(left.keys() | right.keys()) if left.get(k) != right.get(k)}


def plain(item):
    return json.loads(json.dumps(item, sort_keys=True))


def bind_config():
    """User ruling 2026-11-20: bind 20261008 from its own training config, with stage A's checks (prepare_inputs_cl250.py)."""
    from types import SimpleNamespace
    from omegaconf import OmegaConf
    stage_a = json.loads((DATA/'CONFIG_DIFF_CL250.json').read_text(encoding='utf-8'))
    eval_cfg = json.loads((DATA/'eval_config.json').read_text(encoding='utf-8'))
    pinned = {int(seed): bind['sha256'] for seed, bind in stage_a['binds'].items()}
    assert sorted(pinned) == [20261006, 20261007]
    pinned[SEEDS[0]] = CONFIG_SHA
    documents, resolved = {}, {}
    for seed in sorted(pinned):
        run = f'womd-s{seed}-v2'
        path = TRAIN/run/'configs'/(run+'.json')
        assert sha(path) == pinned[seed], f'actual training config SHA mismatch {seed}'
        fields = {k: field['value'] for k, field in json.loads(path.read_text(encoding='utf-8'))['fields'].items()}
        assert Path(fields['unitraj_root']) == UNITRAJ, f'unitraj_root differs {seed}'
        for name, digest in fields['entry_code_sha256'].items():
            assert sha(TRAIN/'code'/name) == digest, f'training entry SHA mismatch {name}'
        if str(TRAIN/'code') not in sys.path:
            sys.path.insert(0, str(TRAIN/'code'))
        from train_entry import check_route_sources, resolve_model_config
        check_route_sources(fields)
        cfg = OmegaConf.to_container(resolve_model_config(SimpleNamespace(OmegaConf=OmegaConf), fields), resolve=True)
        assert all(cfg[k] == v for k, v in INPUT_KEYS.items()), f'CL197 preprocessing mismatch {seed}'
        documents[seed] = dict(path=str(path), sha256=pinned[seed],
                               bound_source_sha256=fields['bound_source_sha256'],
                               bound_import_sha256=fields['bound_import_sha256'])
        resolved[seed] = plain(cfg)
    first, second, third = sorted(pinned)
    for seed in (first, second):
        assert plain(documents[seed]) == plain(stage_a['binds'][str(seed)]), f'stage A bind replay differs {seed}'
        assert plain(differences(resolved[seed], eval_cfg)) == plain(stage_a['train_to_eval'][str(seed)]), \\
            f'stage A train_to_eval replay differs {seed}'
    assert plain(differences(resolved[first], resolved[second])) == plain(stage_a['training_cross_seed']), \\
        'stage A cross-seed replay differs'
    keys = {k: dict(evaluation=eval_cfg.get(k), **{str(s): resolved[s].get(k) for s in sorted(resolved)}) for k in INPUT_KEYS}
    for k, row in keys.items():
        assert all(value == INPUT_KEYS[k] for value in row.values()), f'preprocessing key {k} differs: {row}'
    cross = {str(s): {k: {str(s): v['training'], str(third): v['evaluation']}
                      for k, v in differences(resolved[s], resolved[third]).items()} for s in (first, second)}
    for s, delta in cross.items():
        assert set(delta) <= CROSS_SEED_KEYS, f'cross-seed difference {s} vs {third}: {sorted(delta)}'
    to_eval = differences(resolved[third], eval_cfg)
    assert set(to_eval) <= TRAIN_TO_EVAL_KEYS, f'train to eval difference {third}: {sorted(to_eval)}'
    same = {str(s): {kind: documents[s][kind] == documents[third][kind]
                     for kind in ('bound_source_sha256', 'bound_import_sha256')} for s in (first, second)}
    return dict(binds={str(third): documents[third]}, train_to_eval={str(third): to_eval},
                training_cross_seed=cross, preprocessing_keys=keys, bound_equal_to_seed=same,
                stage_a_replay=dict(binds=True, train_to_eval=True, training_cross_seed=True),
                config_diff_sha256=sha(DATA/'CONFIG_DIFF_CL250.json'), eval_config_sha256=sha(DATA/'eval_config.json'))
'''
r = sub(r, """    return dict(path=str(path), sha256=digest, console_counts=checks, state=record['state'],
                checkpoint_complete=len(events), epoch=events[-1]['epoch'], lineage_sha256=sha(lineage))
""", """    return dict(path=str(path), sha256=digest, console_counts=checks, state=record['state'],
                checkpoint_complete=len(events), epoch=events[-1]['epoch'], lineage_sha256=sha(lineage))
""" + BIND, tag='D3/D5')

r = sub(r, """        third, _ = dirs(20261008)
        third_pid = active_entry(third)
        assert not (third/'job/terminal.json').exists(), 'third seed is no longer training'
        if len(proofs) == 2 and third_pid is not None and gpu is not None:
            return dict(gpu, checkpoints=proofs, third_seed_entry_pid=third_pid,
                        third_seed_launch_path=str(third/'launch.json'), yaml_shas=YAML_SHA,
                        waiting_seconds=time.monotonic()-started)
        waited = time.monotonic()-started
        append_state(f'B0 waiting; terminal and checkpoint checks complete for {sorted(proofs)}; '
                     f'third entry active={third_pid is not None}; GPU threshold met={gpu is not None}; '
                     f'projected remaining={projected} B')
""", """        entry_alive = entry_running()
        if len(proofs) == 1 and not entry_alive and gpu is not None:
            return dict(gpu, checkpoints=proofs, entry_pid=ENTRY_PID, entry_pid_alive=entry_alive,
                        pid_588710_exists=(PROC/str(ENTRY_PID)).exists(), yaml_shas=YAML_SHA,
                        config_bind_sha256=sha(ROOT/'CONFIG_BIND_20261008.json'),
                        waiting_seconds=time.monotonic()-started)
        waited = time.monotonic()-started
        append_state(f'B0 waiting; terminal and checkpoint checks complete for {sorted(proofs)}; '
                     f'entry PID {ENTRY_PID} alive={entry_alive}; GPU threshold met={gpu is not None}; '
                     f'projected remaining={projected} B')
""", tag='D3')
r = sub(r, """    reserved = policy['reserved_seeds']*policy['ledger_bytes_per_seed'][policy['store']]+policy['margin_bytes']
    ready = wait_for_training(reserved)
""", """    reserved = policy['reserved_seeds']*policy['ledger_bytes_per_seed'][policy['store']]+policy['margin_bytes']
    save('CONFIG_BIND_20261008.json', bind_config())
    append_state('CONFIG_BIND_20261008 written')
    ready = wait_for_training(reserved)
""", tag='D5')
r = sub(r, "str(ROOT/'forward_cl250_r3.py')", "str(ROOT/'forward_cl250_s3.py')", tag='D2')
r = sub(r, "    save('DONE_phase_b_r3', ", "    save('DONE_phase_b_s3', ", tag='D2')
r = sub(r, "        save('STOP_phase_b_r3', ", "        save('STOP_phase_b_s3', ", tag='D2')
assert 'r3' not in r, 'leftover r3 reference in run_b'
assert 'r3' not in f.replace("phase_b_r3/ledger_20261006", ''), 'leftover r3 in forward'

out = {'forward_cl250_s3.py': f.encode(), 'run_b_cl250_s3.py': r.encode()}

# ---------------- deploy ----------------
d = read('deploy_phase_b_r3_241.sh')
lines = d.split('\n')
assert lines[20].startswith("    ('forward_cl250_r3.py','c293f25") and lines[21].startswith("    ('run_b_cl250_r3.py','c7fc06d")
lines[20] = "    ('forward_cl250_s3.py','%s','%s')," % (hashlib.sha256(out['forward_cl250_s3.py']).hexdigest(),
                                                      base64.b64encode(out['forward_cl250_s3.py']).decode())
lines[21] = "    ('run_b_cl250_s3.py','%s','%s')," % (hashlib.sha256(out['run_b_cl250_s3.py']).hexdigest(),
                                                    base64.b64encode(out['run_b_cl250_s3.py']).decode())
d = '\n'.join(lines)
d = sub(d, "root=base/'phase_b_r3'\n", "root=base/'phase_b_s3'\n", tag='D2')
d = sub(d, "    stream.write('# CL250 phase_b_r3\\n')\n", "    stream.write('# CL250 phase_b_s3\\n')\n", tag='D2')
d = sub(d, "cd /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3\n", "cd /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3\n", tag='D2')
d = sub(d, "-B run_b_cl250_r3.py > controller_console.log", "-B run_b_cl250_s3.py > controller_console.log", tag='D2')
d = sub(d, "printf 'CL250 phase_b_r3 pid=%s", "printf 'CL250 phase_b_s3 pid=%s", tag='D2')
lines = d.split('\n')
assert 'r3' not in '\n'.join(lines[:20] + lines[22:]), 'leftover r3 in deploy'
out['deploy_phase_b_s3_241.sh'] = d.encode()

# deploy diff with the two base64 lines abbreviated (their decoded contents are the two .py files above)
import difflib
short = lambda text: [line if not (line.startswith("    ('") and len(line) > 300) else '%s...[%d chars; base64 of %s, sha256 %s]' % (
    line[:60], len(line), line.split("'")[1], line.split("'")[3]) for line in text.split('\n')]
patch = '\n'.join(difflib.unified_diff(short(read('deploy_phase_b_r3_241.sh')), short(d), 'deploy_phase_b_r3_241.sh',
                                       'deploy_phase_b_s3_241.sh', lineterm='')) + '\n'
(HERE/'seed3'/'diff_deploy_phase_b_r3_to_s3.patch').write_bytes(patch.encode('utf-8'))

for name, data in out.items():
    target = HERE/name
    if target.exists():
        assert target.read_bytes() == data, 'refusing to overwrite a different ' + name
    else:
        target.write_bytes(data)
    print(hashlib.sha256(data).hexdigest(), name)
