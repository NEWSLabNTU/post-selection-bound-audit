"""r2 (supersedes code_facts_cl612.py, which stays with its record code_facts_01): F26-F29 are read from revision r3
(entry_rev11_cl612_r3) at r3's lines, and F30-F36 are added for r3's stops, its non-persistent buffers, the timing line and AutoBot's
buffers.  F01-F25 are unchanged.

CL612 section 4: the code facts the design note and the contradiction list cite that walk_evidence_cl612.py does not cover (the entry
from train_entry.py:699 to run_fit, the job and the launcher that start it, the checkpoint binding, AutoBot's optimizer).  For each fact it
opens the named file, prints its SHA-256 and the lines around the cited line, and checks that the quoted text is within three lines of it
(or, for an absence fact, nowhere in the file).  Same method as walk_evidence_cl612.py.  Read-only.

usage: python -I -B code_facts_cl612.py"""
import hashlib, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
E = T5 + 'cl117_port_entry/rev11/src/'
M = T5 + 'cl117_port_entry/rev11/tests/real_chain/unitraj/models/'
JOB = T5 + 'cl417_exposure_retraining/launch/job_formal_local.py'
R2 = T5 + 'cl417_exposure_retraining/entry_rev11_cl612_r3/src/train_entry.py'  # r2: revision r3 (the name R2 kept)
FACTS = [  # (id, what, file, line, quoted text, absence text)
    ('F01', 'the entry seeds every generator before the model is built', E + 'train_entry.py', 690, 'seeded = entry_determinism.seed_all(', None),
    ('F02', 'the model is built (on the CPU: nothing moves it before fit)', E + 'train_entry.py', 699, 'model = rt.build_model(cfg)', None),
    ('F03', 'build_model is the AutoBot constructor and nothing else', E + 'train_entry.py', 188, 'return model_class(config=config)', None),
    ('F04', 'the loader generator is a separate generator, seeded with the run seed', E + 'train_entry.py', 715, "generator.manual_seed(values['seed'])", None),
    ('F05', 'source_sha256 is the digest of the bound model sources (check_bound_sources), not of the entry code', E + 'train_entry.py', 647, 'source_shas = check_bound_sources(values)', None),
    ('F06', 'the trainer is constructed from the kwargs (the model is not passed)', E + 'train_entry.py', 837, 'trainer = rt.pl.Trainer(**kwargs)', None),
    ('F07', 'the registered initial-state save runs only in the segment flow', E + 'train_entry.py', 845, "if flow == 'segment':", None),
    ('F08', 'a fresh run passes ckpt_path None', E + 'train_entry.py', 851, "ckpt_path = origin['checkpoint_path'] if origin else None", None),
    ('F09', 'fit is called once, on the built model', E + 'train_entry.py', 853, 'run_fit(trainer, model, loader, ckpt_path)', None),
    ('F10', 'outside test mode the flow is the mode (formal: train)', E + 'train_entry.py', 931, "flow = args.test_submode if args.mode == 'test' else args.mode", None),
    ('F11', 'the entry defines no on_fit_start hook', E + 'train_entry.py', None, None, 'def on_fit_start'),
    ('F12', 'the entry defines no setup hook', E + 'train_entry.py', None, None, 'def setup('),
    ('F13', 'AutoBot configure_optimizers: Adam over self.parameters()', M + 'autobot/autobot.py', 387, 'optimizer = optim.Adam(self.parameters()', None),
    ('F14', 'AutoBot configure_optimizers: MultiStepLR', M + 'autobot/autobot.py', 388, 'scheduler = MultiStepLR(optimizer', None),
    ('F15', 'AutoBot sets no example_input_array (the summary runs no forward)', M + 'autobot/autobot.py', None, None, 'example_input_array'),
    ('F16', 'BaseModel sets no example_input_array', M + 'base_model/base_model.py', None, None, 'example_input_array'),
    ('F17', 'the job accepts entry_revision rev11 or rev12 only', JOB, 826, "if revision not in ('rev11', 'rev12'):", None),
    ('F18', 'the job drops the bound environment names from the child environment', JOB, 922, "env = {k: v for k, v in os.environ.items() if k not in run['env']}", None),
    ('F19', 'the job runs the launcher with -B -I -S', JOB, 926, "argv = [PAYLOAD['interpreter'], '-B', '-I', '-S', DDIR + '/entry_launcher.py'", None),
    ('F20', 'the job state is completed_ + the entry terminal state (the watcher gate)', JOB, 1005, "state = 'completed_' + ctx['result']['terminal_state']", None),
    ('F21', 'the launcher accepts exactly the four bound .pth files in purelib', E + 'entry_launcher.py', 61, "found = sorted(n for n in os.listdir(purelib) if n.endswith('.pth'))", None),
    ('F22', 'the launcher checks every bound entry file by SHA-256', E + 'entry_launcher.py', 97, "raise LaunchRefused('entry code %s: expected %s, found %s' % (name, want, got))", None),
    ('F23', 'the launcher replaces itself with the interpreter on the entry', E + 'entry_launcher.py', 133, 'os.execve(child[0], child, child_env)', None),
    ('F24', 'binding_config_sha256 leaves out entry_code_sha256 and run_identity (BINDING_OUT)', E + 'entry_checkpoint.py', 37, "'budget_verification_reserve_bytes', 'coverage_declared', 'entry_code_sha256',", None),
    ('F25', 'binding_config_sha256 is over every other config value (exp_name and the directories included)', E + 'entry_checkpoint.py', 340, 'kept = {k: v for k, v in values.items() if k not in BINDING_OUT}', None),
    ('F26', 'revision r3: the record is made only in the train flow', R2, 1057, "initial_record = InitialStateRecord(limits, model) if flow == 'train' else None", None),
    ('F27', 'revision r3: the record is the first thing of the first on_train_batch_start', R2, 723, 'if initial is not None and not initial.done:', None),
    ('F28', 'revision r3: the build point is read right before run_fit', R2, 1078, 'initial_record.build_point = build_point_digests(model)', None),
    ('F29', 'revision r3: the state file goes through the registered bounded writer and the budget guard', R2, 566, 'entry_budget.save_state_bounded(rt.torch, copies, path', None),
    ('F30', 'revision r3: the record stop, after the record and its event', R2, 604, "raise RuntimeError('CL612: the initial-state record fails", None),
    ('F31', 'revision r3: the first-forward stop, after its record and event', R2, 668, "raise RuntimeError('CL612: the first-forward check fails", None),
    ('F32', 'revision r3: the stop when the check did not fire in the first batch', R2, 740, "raise RuntimeError('CL612: the first-forward check did not fire", None),
    ('F33', 'revision r3: the one-shot hooks sit on every submodule of the recorded object', R2, 626, 'handles.append(module.register_forward_pre_hook(first_forward))', None),
    ('F34', 'revision r3: non-persistent buffers are digested', R2, 527, 'def non_persistent_digests(pl_module, state_names):', None),
    ('F35', 'revision r3: the first timing mark is taken after the record', R2, 726, 'self.timing_start = time.perf_counter()', None),
    ('F36', 'AutoBot registers no buffer of its own', M + 'autobot/autobot.py', None, None, 'register_buffer'),
]
sha = lambda b: hashlib.sha256(b).hexdigest()
bad = 0
for fid, what, path, line, quote, absent in FACTS:
    data = open(path, 'rb').read()
    lines = data.decode('utf-8').split('\n')
    rel = path.replace(T5, '')
    if absent is not None:
        hits = [i + 1 for i, l in enumerate(lines) if absent in l]
        ok = not hits
        print('%s %s | %s | %s sha256 %s | absent %r: %s' % ('PASS' if ok else 'FAIL', fid, what, rel, sha(data), absent,
                                                           'nowhere' if ok else 'found at %s' % hits))
    else:
        window = [(i + 1, lines[i]) for i in range(max(0, line - 4), min(len(lines), line + 3))]
        found = [n for n, l in window if quote in l]
        ok = bool(found)
        print('%s %s | %s | %s sha256 %s | cited :%d, found at %s' % ('PASS' if ok else 'FAIL', fid, what, rel, sha(data), line, found))
        for n, l in window:
            print('      %5d%s %s' % (n, '>' if n in found else ' ', l.rstrip()[:200]))
    bad += not ok
print('CODE_FACTS facts=%d failed=%d' % (len(FACTS), bad))
sys.exit(0 if bad == 0 else 10)
