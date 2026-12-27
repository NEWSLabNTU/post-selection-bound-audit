"""Make ndp_t1/r5/host241/t1_run.py (version r5) from the r4 copy beside it (fa9920d2...), research 11, 2026-12-23.
usage: python -I -B mk_t1_run_r5.py
Each replacement must occur exactly once; the result is written over the r4 copy in r5/host241 (a copy made for this,
never run, referenced or digested as r5).  Prints the new digest."""
import hashlib
from pathlib import Path

p = Path(__file__).resolve().parent / 'host241' / 't1_run.py'
t = p.read_bytes().decode('utf-8')
assert hashlib.sha256(t.encode('utf-8')).hexdigest() == 'fa9920d21a0678e543d371117424f4a60d8385b8c667c14f5fffcd713f65d920'
R = []


def rep(old, new):
    assert t.count(old) == 1, old[:80]
    R.append((old, new))


rep('''Exit codes: 0 once() returned''', '''Version r5 (research 11, 2026-12-23, ndp_t1/r5/host241): supplement SUPP01_NDP_T1_RUNTIME_20261223.md (b26f3df4...)
section 2 items 1 and 3, the owner's 20:50 "8 个线程...同意", and SUPP02 (ed9732bc...) section 1:
  - policy training goes back to the policy core's default of 8 threads (core.Config(); r4 forced threads=1); the
    session names 8 pinned cores ('cpus', none of S5's 0, 1, 3); the main-table fits run as before (BLAS environment 1,
    torch threads 1, and torch threads set back to 1 after each seed's policy training);
  - the entry is r5 (entry35: win35, the per-window quantities of SUPP01 section 3, before flags31 and fde33);
  - 'worker_bytes' (the reader's kernel memory limit) is a session value: a rehearsal may give 20 to 48 GiB, to measure
    the peak; a formal session is refused until FORMAL_BYTES is set from the measured peaks (SUPP02 section 1: "余量由
    我据这几个数定");
  - a rehearsal session may set 'policy_steps' [1, 2, 3] (the local quick walk's policy budgets) and 'timing_steps'
    200 (per learned policy, the seconds per step at 8 threads); a formal session must give null and 0;
  - t1_prog35.Progress writes progress lines into admin/log.jsonl (seed, fit, fit stage, policy, policy fit, private,
    joint; resident memory with each line; each seed's own peak).
No other change.
Exit codes: 0 once() returned''')
rep("""S5_CPUS = (0, 1, 3)
WORKER_BYTES = 20 * 2 ** 30
""", """S5_CPUS = (0, 1, 3)
FORMAL_BYTES = None                 # set from the measured peaks before any formal session (SUPP02 section 1)
REHEARSAL_BYTES = (20 * 2 ** 30, 48 * 2 ** 30)
POLICY_THREADS = 8
SHORT_STEPS = [1, 2, 3]
TIMING_STEPS = 200
""")
rep("""KEYS = {'attempt', 'mode', 'root', 'package_sha256', 'kit_sha256', 'absent', 'cpu', 'worker_bytes', 'threads',
        'end_ns', 'release_sha256', 'external', 'projection', 'numeric_inventory_sha256', 'fake'}""",
    """KEYS = {'attempt', 'mode', 'root', 'package_sha256', 'kit_sha256', 'absent', 'cpus', 'worker_bytes', 'policy_threads',
        'policy_steps', 'timing_steps', 'end_ns', 'release_sha256', 'external', 'projection', 'numeric_inventory_sha256',
        'fake'}""")
rep("""WATCH = ('tables29', 'tables21', 'executed29', 'gain20', 'main', 'fde33', 'flags31')""",
    """WATCH = ('tables29', 'tables21', 'executed29', 'gain20', 'main', 'fde33', 'flags31', 'win35')""")
rep("""    need(type(s['cpu']) is int and s['cpu'] >= 0 and s['cpu'] not in S5_CPUS, 'cpu')
    need(s['worker_bytes'] == WORKER_BYTES and s['threads'] == 1, 'run settings')
""", """    c = s['cpus']
    need(type(c) is list and len(c) == POLICY_THREADS and all(type(x) is int and x >= 0 for x in c)
         and c == sorted(set(c)) and not set(c) & set(S5_CPUS), 'cpus')
    need(s['policy_threads'] == POLICY_THREADS, 'policy threads')
    if mode == 'formal':
        need(FORMAL_BYTES is not None, 'formal memory limit not set')
        need(s['worker_bytes'] == FORMAL_BYTES and s['policy_steps'] is None and s['timing_steps'] == 0,
             'formal run settings')
    else:
        need(type(s['worker_bytes']) is int and REHEARSAL_BYTES[0] <= s['worker_bytes'] <= REHEARSAL_BYTES[1]
             and s['worker_bytes'] % 2 ** 30 == 0, 'rehearsal memory limit')
        need(s['policy_steps'] in (None, SHORT_STEPS) and s['timing_steps'] in (0, TIMING_STEPS), 'rehearsal steps')
""")
rep("""    need(s['cpu'] in os.sched_getaffinity(0), 'cpu not allowed')
    os.sched_setaffinity(0, {s['cpu']})
""", """    need(set(s['cpus']) <= os.sched_getaffinity(0), 'cpus not allowed')
    os.sched_setaffinity(0, set(s['cpus']))
""")
rep("""    import entry32 as t
""", """    import entry35 as t
""")
rep("""    import main, policies, bind_pc, training30, env_link_pc, source5, flags31, fde33, accept30, t1_judge_r2
    import site_custody
""", """    import main, policies, bind_pc, training30, env_link_pc, source5, flags31, fde33, win35, accept30, t1_judge_r2
    import site_custody, t1_prog35
""")
rep("""    for mod in (t, site, bind_pc, training30, env_link_pc, flags31, fde33, accept30, t1_judge_r2):""",
    """    for mod in (t, site, bind_pc, training30, env_link_pc, flags31, fde33, win35, accept30, t1_judge_r2, t1_prog35):""")
rep("""    # Run settings as S5 (entry5.py 125-143): policy threads 1, kernel memory limit 20 GiB.
    policies.core.Config = functools.partial(policies.core.Config, threads=1)
""", """    # Policy training: the core's default threads (8); a rehearsal may shorten the budgets.  Kernel limit: the session's.
    if s['policy_steps'] is not None:
        policies.core.Config = functools.partial(policies.core.Config, budgets=tuple(s['policy_steps']))
""")
rep("""    need(policies.core.Config().threads == 1, 'policy threads')
    single = (os.sched_getaffinity(0) == {s['cpu']} and torch.get_num_threads() == torch.get_num_interop_threads() == 1
              and not torch.cuda.is_initialized() and len(os.listdir('/proc/self/task')) == 1)
    need(single, 'single thread')
    log('settings', cpu=s['cpu'], policy_threads=1, torch_threads=1, kernel_bytes=s['worker_bytes'])
""", """    pc = policies.core.Config()
    need(pc.threads == POLICY_THREADS and list(pc.budgets) == (s['policy_steps'] or list(policies.core.BUDGETS)),
         'policy settings')
    single = (os.sched_getaffinity(0) == set(s['cpus']) and torch.get_num_threads() == torch.get_num_interop_threads()
              == 1 and not torch.cuda.is_initialized() and len(os.listdir('/proc/self/task')) == 1)
    need(single, 'single thread before the policy training')
    log('settings', cpus=s['cpus'], policy_threads=pc.threads, policy_budgets=list(pc.budgets), torch_threads=1,
        kernel_bytes=s['worker_bytes'], timing_steps=s['timing_steps'])
""")
rep("""                  torch_threads=1, interop_threads=1, policy_threads=1, blas_threads=1,
                  kernel_memory_bytes=s['worker_bytes'], device='cpu')""",
    """                  torch_threads=1, interop_threads=1, policy_threads=POLICY_THREADS, blas_threads=1,
                  cpus=s['cpus'], kernel_memory_bytes=s['worker_bytes'], device='cpu')""")
rep("""                  precision='bound code defaults on CPU, no GPU', layout='p01 package %s; one pinned core; 1 thread'
                  % s['package_sha256'][:8],""",
    """                  precision='bound code defaults on CPU, no GPU',
                  layout='p01 package %s; %d pinned cores; main-table fits 1 thread; policy training %d threads'
                  % (s['package_sha256'][:8], len(s['cpus']), POLICY_THREADS),""")
rep("""        line = dict(dry='ok', attempt=s['attempt'], mode=s['mode'], cpu=s['cpu'], pin=pin,""",
    """        line = dict(dry='ok', attempt=s['attempt'], mode=s['mode'], cpus=s['cpus'], pin=pin,""")
rep("""    journal.commit('begin', dict(pin=pin, mode=s['mode'], package=s['package_sha256'], kit=s['kit_sha256'],
                                 cpu=s['cpu'], tables29=identity29, inventory=sha(inv)))
    log('begin')
    result = dict(attempt=s['attempt'], mode=s['mode'], session=digest, cpu=s['cpu'], pin=pin, status='fault',
                  tables29_before=identity29)""",
    """    journal.commit('begin', dict(pin=pin, mode=s['mode'], package=s['package_sha256'], kit=s['kit_sha256'],
                                 cpus=s['cpus'], tables29=identity29, inventory=sha(inv)))
    log('begin')
    result = dict(attempt=s['attempt'], mode=s['mode'], session=digest, cpus=s['cpus'], pin=pin, status='fault',
                  tables29_before=identity29)
    progress = t1_prog35.Progress(main, policies, kernel, log, timing_steps=s['timing_steps']).install()""")
rep("""    result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]
""", """    result['fde_log'] = [list(map(str, x)) for x in fde33.LOG]
    result['win_log'] = [list(map(str, x)) for x in win35.LOG]
    progress.uninstall()
    result['timing'] = progress.timed
    result['seed_peaks'] = progress.peaks
""")
for old, new in R:
    t = t.replace(old, new)
assert '\r' not in t
p.write_bytes(t.encode('utf-8'))
print('t1_run r5', hashlib.sha256(t.encode('utf-8')).hexdigest())
