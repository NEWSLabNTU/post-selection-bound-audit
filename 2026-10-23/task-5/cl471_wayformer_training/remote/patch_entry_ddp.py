"""CL471 supplement 03: two-process data parallel for the Wayformer entry (applied on top of patch_entry.py output).
Each rank is launched externally with its own CUDA_VISIBLE_DEVICES (Lightning's external-launch environment: NODE_RANK, LOCAL_RANK=0,
WORLD_SIZE, MASTER_ADDR, MASTER_PORT), one device per process, num_nodes = world size.  Global rank 0 does everything the single-process
entry does; other ranks ("followers") run the same read-only checks and the same training but never reserve, create the root, write the
lineage, the sample manifest or a checkpoint; they write only rank-suffixed logs inside rank 0's run directory.
Nothing here touches the loss, the optimizer, the scheduler or the sampler (Lightning's own DistributedSampler is what splits the data).
usage: python patch_entry_ddp.py ENTRY_DIR"""
import pathlib, sys

D = pathlib.Path(sys.argv[1])
LOG = []


def rep(fname, old, new, tag, count=1):
    p = D / fname
    s = p.read_text(encoding='utf-8')
    n = s.count(old)
    if n != count:
        raise SystemExit('%s: %s matched %d times, expected %d' % (fname, tag, n, count))
    with open(p, 'w', encoding='utf-8', newline='\n') as h:  # keep LF
        h.write(s.replace(old, new))
    LOG.append((fname, tag))


# P1 per-device batch: the global batch divided by every device of the run (devices x num_nodes); upstream train.py line 27 divides by len(devices)
rep('train_entry.py', "    return max(values['train_batch_size'] // (devices if type(devices) is int else len(devices)), 1)  # upstream train.py line 27; on cpu devices is the count",
    "    per_node = devices if type(devices) is int else len(devices)\n"
    "    return max(values['train_batch_size'] // (per_node * values.get('num_nodes', 1)), 1)  # upstream train.py line 27; CL471 supp03: x num_nodes", 'P1 per-device batch')
# P2 trainer: num_nodes
rep('train_entry.py', "            'gradient_clip_val': None, 'accumulate_grad_batches': values['accumulate_grad_batches'], 'default_root_dir': run_dir}",
    "            'gradient_clip_val': None, 'accumulate_grad_batches': values['accumulate_grad_batches'], 'default_root_dir': run_dir,\n"
    "            'num_nodes': values.get('num_nodes', 1)}  # CL471 supp03", 'P2 num_nodes')
# P3 rank helpers and follower file writer
rep('train_entry.py', "def check_fresh_root(values, flow):",
    '''def ddp_rank(values):
    """CL471 supp03: global rank of this process under the external launch (one device per process); 0 when num_nodes is 1."""
    if values.get('num_nodes', 1) == 1:
        return 0
    world, local = os.environ.get('WORLD_SIZE'), os.environ.get('LOCAL_RANK')
    if world != str(values['num_nodes']) or local != '0' or 'NODE_RANK' not in os.environ:
        raise Refused(EXIT_CONFIG, 'num_nodes %d needs WORLD_SIZE=%d, LOCAL_RANK=0 and NODE_RANK set, found %r %r %r'
                      % (values['num_nodes'], values['num_nodes'], world, local, os.environ.get('NODE_RANK')))
    return int(os.environ['NODE_RANK'])


class FollowerFiles:
    """CL471 supp03: what a non-zero rank writes: only its own rank-suffixed files, inside rank 0's run directory; never the budget,
    never a file rank 0 owns.  Same JSON row format as ControlledFiles."""

    def __init__(self, root, rank):
        self.root, self.rank = os.path.abspath(root), rank

    def _check(self, path):
        base = os.path.basename(path)
        if ('rank%d' % self.rank) not in base or not os.path.abspath(path).startswith(self.root + os.sep):
            raise RuntimeError('follower rank %d refuses to write %s' % (self.rank, path))

    def append_row(self, path, row, budget='log'):
        self._check(path)
        with open(path, 'a', encoding='utf-8', newline='\\n') as handle:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\\n')

    def write_new(self, path, data):
        self._check(path)
        with open(path, 'xb') as handle:
            handle.write(data)


class FollowerGuard:
    """CL471 supp03: stands in for the budget guard on a non-zero rank; it never saves (Lightning writes checkpoints on global rank 0 only)."""
    follower = True
    backend = None

    def recheck_during_write(self, *args, **kwargs):
        return None


def check_fresh_root(values, flow):''', 'P3 rank helpers')
# P4 run_inner: rank 0 checks the fresh root; a shared run id for every rank
rep('train_entry.py', "    check_fresh_root(values, flow)\n", "    rank = ddp_rank(values)\n    if rank == 0:  # CL471 supp03: followers write into rank 0's root\n        check_fresh_root(values, flow)\n", 'P4 fresh root rank 0')
rep('train_entry.py', "    run_id = uuid.uuid4().hex\n",
    "    run_id = uuid.uuid4().hex\n"
    "    if values.get('num_nodes', 1) > 1:  # CL471 supp03: one run identity shared by the ranks, given by the job\n"
    "        run_id = os.environ.get('CL471_RUN_ID') or ''\n"
    "        if len(run_id) != 32 or any(c not in '0123456789abcdef' for c in run_id):\n"
    "            raise Refused(EXIT_CONFIG, 'num_nodes > 1 needs CL471_RUN_ID, 32 lowercase hex characters')\n", 'P4 shared run id')
# P5 reservation only on rank 0
rep('train_entry.py', """    # Every refusal so far left the disk untouched.  From here on a failure leaves a root that must be settled.
    limits = entry_budget.BudgetLimits.from_values(values)""",
    """    # Every refusal so far left the disk untouched.  From here on a failure leaves a root that must be settled.
    limits = entry_budget.BudgetLimits.from_values(values)
    if rank != 0:  # CL471 supp03: a follower reserves nothing and settles nothing; rank 0 owns the root and its budget
        state = {'guard': None, 'reservation': None, 'settled': True, 'ctx': None, 'stop_start': stop_start, 'follower': rank}
        return _reserved_run(args, values, config_sha, flow, rt, cfg, model, loader, generator, FollowerFiles(run_dir, rank), FollowerGuard(), events,
                             state, startup, launch, imports, source_shas, binding, binding_sha, manifest, sample_indices, view, origin, records,
                             run_id, branch_id, root_id, output, run_dir, checkpoint_dir, lineage_path, limits)""", 'P5 follower branch')
# P6 _reserved_run: follower waits for rank 0's run dir and writes only rank-suffixed records
rep('train_entry.py', """    save_binding_record(files, output, state, root_id, run_id)
    files.makedirs(os.path.join(output, 'runs'))
    files.makedirs(run_dir)
    files.makedirs(checkpoint_dir)
    events.attach(files, os.path.join(run_dir, 'run_events.jsonl'))
    write_run_record(files, run_dir, args, config_sha, binding_sha, values, source_shas, launch, startup, imports, state['reservation'])
    files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), manifest)
""", """    follower = state.get('follower')
    if follower:  # CL471 supp03
        waited = 0
        while not os.path.isdir(run_dir):
            if waited >= 3600:
                raise Refused(EXIT_CONFIG, 'follower rank %d: rank 0 run directory %s did not appear within an hour' % (follower, run_dir))
            time.sleep(5)
            waited += 5
        events.attach(files, os.path.join(run_dir, 'run_events_rank%d.jsonl' % follower))
        events({'kind': 'follower_start', 'rank': follower, 'waited_s': waited, 'manifest_sha256': binding['manifest_sha256'], 'binding_config_sha256': binding_sha})
        record = {'schema': 'cl471-follower-run-record-v1', 'rank': follower, 'argv': list(sys.argv), 'config_file_sha256': config_sha,
                  'binding_config_sha256': binding_sha, 'source_sha256': source_shas, 'packages': package_versions(), 'seed': values['seed'],
                  'env_whitelist': entry_determinism.snapshot_env(), 'values': {k: v for k, v in values.items()}}
        files.write_new(os.path.join(run_dir, 'run_record_rank%d.json' % follower), json.dumps(record, ensure_ascii=False, indent=1, sort_keys=True).encode('utf-8'))
    else:
        save_binding_record(files, output, state, root_id, run_id)
        files.makedirs(os.path.join(output, 'runs'))
        files.makedirs(run_dir)
        files.makedirs(checkpoint_dir)
        events.attach(files, os.path.join(run_dir, 'run_events.jsonl'))
        write_run_record(files, run_dir, args, config_sha, binding_sha, values, source_shas, launch, startup, imports, state['reservation'])
        files.write_new(os.path.join(run_dir, 'sample_manifest.jsonl'), manifest)
""", 'P6 follower start')
rep('train_entry.py', """    files.append_row(lineage_path, {
        'kind': 'run_start', 'schema': 'cl94-run-lineage-v2',""", """    if not follower:  # CL471 supp03: the lineage is rank 0's
      files.append_row(lineage_path, {
        'kind': 'run_start', 'schema': 'cl94-run-lineage-v2',""", 'P6 lineage rank 0')
rep('train_entry.py', """    if flow == 'segment':
        initial = os.path.join(run_dir, 'initial_model_state.pt')""", """    if flow == 'segment' and not follower:  # CL471 supp03: rank 0 only
        initial = os.path.join(run_dir, 'initial_model_state.pt')""", 'P6 initial state rank 0')
rep('train_entry.py', """        final = os.path.join(run_dir, final_name)
        guard.before_save('final_state', needed=limits.save_hard_limit_bytes)
        trainer.save_checkpoint(final)
        guard.after_save(final, 'final_state', lineage_check.sha256_file(final))
        events({'kind': 'final_checkpoint', 'path': final, 'sha256': lineage_check.sha256_file(final), 'global_step': trainer.global_step})""",
    """        final = os.path.join(run_dir, final_name)
        if follower:  # CL471 supp03: every rank enters save_checkpoint (a collective); Lightning writes on global rank 0 only
            trainer.save_checkpoint(final)
        else:
            guard.before_save('final_state', needed=limits.save_hard_limit_bytes)
            trainer.save_checkpoint(final)
            guard.after_save(final, 'final_state', lineage_check.sha256_file(final))
            events({'kind': 'final_checkpoint', 'path': final, 'sha256': lineage_check.sha256_file(final), 'global_step': trainer.global_step})""", 'P6 final checkpoint')
rep('train_entry.py', """    entry_determinism.assert_mode(rt.torch, values['deterministic'], values['benchmark'])
    if formal:
        return _formal_end(""", """    entry_determinism.assert_mode(rt.torch, values['deterministic'], values['benchmark'])
    if follower:  # CL471 supp03: rank 0 decides the terminal state and settles
        events({'kind': 'follower_end', 'rank': follower, 'completed_epochs': ctx.completed, 'global_step': trainer.global_step})
        return {'status': 'follower_finished', 'rank': follower, 'run_id': run_id, 'root_id': root_id, 'run_dir': run_dir, 'completed_epochs': ctx.completed}
    if formal:
        return _formal_end(""", 'P6 follower end')
# P7 recorder: coverage file per rank
rep('train_entry.py', "            files.write_new(os.path.join(run_dir, 'coverage.json'), json.dumps(coverage, sort_keys=True).encode('utf-8'))",
    "            rank = getattr(trainer, 'global_rank', 0)  # CL471 supp03: a follower writes coverage_rank<r>.json\n"
    "            files.write_new(os.path.join(run_dir, 'coverage.json' if rank == 0 else 'coverage_rank%d.json' % rank), json.dumps(coverage, sort_keys=True).encode('utf-8'))", 'P7 coverage per rank')
# P8 config field num_nodes
rep('entry_config.py', """    'pin_memory': (PENDING,""", """    'num_nodes': (PENDING, 'CL471 补充 03：进程数（每进程一张卡，外部启动）；1 = 单卡', 'train_entry.build_trainer_kwargs；train_entry.per_device_batch', [], _typed(_pos_int, 'must be a positive int'), ALL),
    'pin_memory': (PENDING,""", 'P8 num_nodes field')
rep('entry_config.py', "'deterministic', 'benchmark', 'pin_memory')  # rev11: four; CL471: three",
    "'deterministic', 'benchmark', 'pin_memory', 'num_nodes')  # rev11: four; CL471: three; supp03: num_nodes", 'P8 stage list')
for f, t in LOG:
    print('%-22s %s' % (f, t))
print('applied', len(LOG))
