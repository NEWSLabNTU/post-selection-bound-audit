"""142 phase runner. Same checks as phase.py on 241, lines 60-78, 95-173 and 211-223.

    python -I -B <root>/service/phase142.py PHASE    one phase, one process, one use
    python -I -B <root>/service/phase142.py chain    receive_history, then the three forwards
    python -I -B <root>/service/phase142.py observe  print the live device values, read only
    python -I -B <root>/service/phase142.py try_hold BYTES  take and drop that much memory, print, exit

PHASE: receive_history, s20261006, s20261007, s20261008, send_s20261006 .. send_s20261008.
Runs under tmux. A phase writes access, then done, or stop when it fails after access.
The chain starts the next phase only when the one before exited 0 and left its done.
Forwards hold access.lock. Returns hold transfer.lock, so a return can run while the
next seed is computed. Nothing here retries, deletes, installs or picks another card.
Before each forward the chain waits until the card has the released free memory twice in a row.
Nothing is written while it waits, and <root>/service/ex/chain.cancel ends the wait.
A forward then takes HOLD bytes into its own PyTorch cache, so the memory is still its own
when the control step, which uses almost none, is over.
"""
import fcntl
import json
import os
import platform
import re
import resource
import socket
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CODE = ROOT / 'code'
sys.path.insert(0, str(HERE))
import cards
import svc
from cards import AUTH, EX, ORDER, SEEDS, digest, load, need, new

CHAIN = ('receive_history',) + SEEDS
SENDS = tuple('send_' + s for s in SEEDS)
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
HOLD = 28_000_000_000
GAP = 20
STARTED = False


def tool(*argv):
    return subprocess.check_output(argv, env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C'}, text=True)


def section(index):
    """The driver's text for the only instance on one card."""
    parts = re.split(r'(?m)^ +MIG Device *$', tool('nvidia-smi', '-q', '-i', str(index)))
    need(len(parts) == 2, 'driver lists %d instance sections' % (len(parts) - 1))
    return parts[1]


def memory(text):
    """(total, free) MiB of the instance."""
    fb = text[text.index('FB Memory Usage'):]
    return tuple(int(re.search(k + r'\s*:\s*(\d+) MiB', fb).group(1)) for k in ('Total', 'Free'))


def wait_card(stage, line):
    """Returns after two readings in a row with at least `line` MiB free. A failed reading counts as not enough."""
    good, t0, said = 0, time.time(), 0.0
    while True:
        need(not os.path.lexists(EX / 'chain.cancel'), 'wait cancelled on this host')
        try:
            free = memory(section(0))[1]
        except (subprocess.CalledProcessError, OSError, ValueError, AttributeError):
            free = -1
        good = good + 1 if free >= line else 0
        if good == 2:
            print('CARD READY %s free=%d line=%d waited=%ds %s' % (stage, free, line, time.time() - t0, time.strftime('%F %T')), flush=True)
            return
        if not good and time.time() - said > 300:
            said = time.time()
            print('WAIT CARD %s free=%d line=%d waited=%ds %s' % (stage, free, line, time.time() - t0, time.strftime('%F %T')), flush=True)
        time.sleep(GAP)


def hold(count):
    """Take one block and drop the variable. PyTorch keeps it for this process as long as nobody calls empty_cache."""
    import torch
    block = torch.empty(count, dtype=torch.uint8, device='cuda:0')
    del block
    kept = torch.cuda.memory_reserved(0)
    print('HOLD asked=%d kept=%d in use=%d' % (count, kept, torch.cuda.memory_allocated(0)), flush=True)
    need(kept >= count, 'the block was not kept')


class Context:
    digest = staticmethod(lambda path: digest(path))
    root = ROOT
    hold = 0

    def __init__(self, config, permit):
        self.config = config
        self.permit = permit

    def file(self, binding):
        path = Path(binding['path'])
        need(re.fullmatch('[a-f0-9]{64}', binding['sha256']) and path.is_absolute() and path.resolve() == path
             and ROOT in path.parents and digest(path) == binding['sha256'], 'bound file')
        return path

    def read(self, binding):
        return load(self.file(binding))

    def bound(self, path):
        need(ROOT in path.parents and path.resolve() == path, 'path outside the root')
        return dict(path=str(path), sha256=digest(path))

    def output(self, path):
        return self.read(self.bound(path))

    def save(self, stem, data):
        path = ROOT / (stem + '.json')
        new(path, data)
        return self.bound(path)

    def observe_device142(self):
        """Live values from the driver and from CUDA in this process. No default is filled in."""
        import torch
        visible = os.environ['CUDA_VISIBLE_DEVICES']
        parent, inst = None, {}
        for line in tool('nvidia-smi', '-L').splitlines():
            m = re.match(r'GPU (\d+): .*\(UUID: (GPU-[0-9a-f-]+)\)', line)
            if m:
                parent = (int(m.group(1)), m.group(2))
            m = re.match(r'\s+MIG (\S+)\s+Device\s+\d+: \(UUID: (MIG-[0-9a-f-]+)\)', line)
            if m:
                inst[m.group(2)] = (m.group(1),) + parent
        need(visible in inst, 'visible instance is not listed by the driver')
        profile, index, gpu = inst[visible]
        need(sum(v[2] == gpu for v in inst.values()) == 1, 'more than one instance on this card')
        driver = tool('nvidia-smi', '-i', str(index), '--query-gpu=driver_version', '--format=csv,noheader').strip()
        text = section(index)
        one = [re.findall(p, text) for p in (r'GPU Instance ID\s*:\s*(\d+)', r'Compute Instance ID\s*:\s*(\d+)')]
        need([len(x) for x in one] == [1, 1], 'instance section')
        total, free = memory(text)
        need(torch.cuda.device_count() == 1, 'CUDA sees another number of devices')
        p = torch.cuda.get_device_properties(0)
        # torch reports the parent uuid for an instance. One visible device, same parent, same
        # profile in the name and the same memory size identify the single instance above.
        need('GPU-' + str(p.uuid) == gpu and p.name.endswith('MIG ' + profile), 'CUDA device is not that instance')
        if self.hold:
            hold(self.hold)  # after the free value was read, the bound code compares that value
        return dict(host=socket.gethostname(), physical_index=index, parent_uuid=gpu, mig_uuid=visible, profile=profile,
                    driver=driver, total_mib=total, cuda_total_bytes=p.total_memory, gi=int(one[0][0]), ci=int(one[1][0]),
                    cuda_uuid=visible, visible_count=torch.cuda.device_count(), cuda_index=torch.cuda.current_device(),
                    free_mib=free)


def receipt(name, pin, a):
    """One finished phase on this host: done, permit and access agree with each other and with a."""
    d = load(ROOT / (name + '.done.json'), pin)
    cards.clean(name)
    need(d['phase'] == name and d['inventory'] == a['inventory_sha256'] and d['status'] == 'PASS'
         and d['item13'] == a['item13_sha256'], name + ' done')
    old = load(AUTH / (name + '.json'), d['permit'])
    need(old['scope'] == 'Wayformer-nuPlan-7b' and old['phase'] == name and old['attempt'] == 1 and old['owner']
         and old['signed_at'] and old['truth_join'] is False and old['item13_sha256'] == a['item13_sha256']
         and old['inventory_sha256'] == a['inventory_sha256']
         and old['accepted_comparison'] == a['accepted_comparison'], name + ' permit')
    need(load(ROOT / (name + '.access.json')) == dict(inventory=a['inventory_sha256'], permit=d['permit'], phase=name),
         name + ' access')
    return d['private'], old


def check_chain(ctx, names, history_pin):
    """names is the prefix whose private results this phase needs. build, compare and project
    ran on 241: their digests are pinned by the coordinator's release, not read from here."""
    a = ctx.permit
    pins = a['prior']
    r = load(HERE / 'release.json', a['release_sha256'])
    need(set(pins) == set(names) and {k: pins[k] for k in ORDER[:3]} == r['prior'], 'prior set')
    need(all(re.fullmatch('[a-f0-9]{64}', v) for v in pins.values()), 'prior form')
    prior = {'build': {}, 'compare': {'comparison': {'sha256': a['accepted_comparison']}}, 'project': {}}
    if history_pin is not None:
        got, old = receipt('receive_history', history_pin, a)
        need(old['prior'] == {k: pins[k] for k in ORDER[:3]}, 'history prefix')
        prior['project'] = ctx.read(got['projection'])
        need(prior['project']['comparison']['sha256'] == a['accepted_comparison'], 'history comparison')
    for name in names[3:]:
        prior[name], old = receipt(name, pins[name], a)
        need(old['prior'] == {k: pins[k] for k in names[:names.index(name)]}, name + ' prefix')
    return prior


def admit(stage, permit_sha):
    """Everything before the access record. Returns the context, the prefix and the held lock."""
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize and os.environ.get('TMUX'), 'python or tmux')
    need(stage in CHAIN + SENDS and os.getuid() == os.geteuid() == 1000090, 'phase or user')
    need(ROOT.parent == Path('/tmp3/thsxw_wf') and socket.gethostname() == 'arm-a100'
         and platform.machine() == 'aarch64', 'place')
    for s in ('access', 'stop', 'done'):
        need(not os.path.lexists(ROOT / ('%s.%s.json' % (stage, s))), '%s already has %s' % (stage, s))
    permit = load(AUTH / (stage + '.json'), permit_sha)
    need(permit['scope'] == 'Wayformer-nuPlan-7b' and permit['phase'] == stage and permit['owner'] and permit['signed_at']
         and permit['truth_join'] is False and type(permit['attempt']) is int and permit['attempt'] == 1, 'permit')
    need(digest(AUTH / 'item13.md') == permit['item13_sha256'], 'item13')
    bundle = load(ROOT / 'inventory.json', permit['inventory_sha256'])
    cfg = bundle['142']
    need(set(bundle) == {'241', '142'} and cfg['host'] == socket.gethostname() and cfg['root'] == str(ROOT), 'inventory')
    need(cfg['state'] == 'BOUND' and cfg['python'] == sys.executable and cfg['mig_uuid'] == MIG
         and cfg['sources'] == bundle['241']['peer']['sources'], 'inventory 142')
    for rel, h in cfg['sources'].items():
        need(CODE in (CODE / rel).parents and digest(CODE / rel) == h, 'source ' + rel)
    ctx = Context(cfg, permit)
    ctx.file(cfg['models'])
    need(os.environ.get('CUDA_VISIBLE_DEVICES') == (MIG if stage in SEEDS else ''), 'visible device')
    st = os.statvfs(ROOT)
    need(st.f_bavail * st.f_frsize >= permit['required_free_bytes'] > 0
         and st.f_favail >= permit['required_inodes'] > 0, 'space')
    lock = os.open(ROOT / ('transfer.lock' if stage in SENDS else 'access.lock'), os.O_CREAT | os.O_RDWR, 0o600)
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    for s in ('access', 'stop', 'done'):
        need(not os.path.lexists(ROOT / ('%s.%s.json' % (stage, s))), '%s already has %s' % (stage, s))
    seed = stage[-9:]
    if stage == 'receive_history':
        prior = check_chain(ctx, ORDER[:3], None)
    elif stage in SEEDS:
        prior = check_chain(ctx, ORDER[:ORDER.index(seed)], permit['local_history_done_sha256'])
    else:
        prior = check_chain(ctx, ORDER[:ORDER.index(seed) + 1], cards.done_pin('receive_history'))
    return ctx, prior, lock


def run(stage, permit_sha, service=None):
    global STARTED
    ctx, prior, lock = admit(stage, permit_sha)
    a = ctx.permit
    if stage in SEEDS:
        import torch  # slow on a busy disk, so it comes before the last look at the card
        wait_card(stage, a['minimum_free_MiB'])
        ctx.hold = HOLD
    ctx.save(stage + '.access', dict(inventory=a['inventory_sha256'], permit=permit_sha, phase=stage))
    STARTED = True
    sys.path.insert(0, str(CODE))
    if stage in SEEDS:
        from forward142 import forward
        result = forward(ctx, int(stage[1:]), prior['project'], prior)
    else:
        import dependencies142
        ack = dependencies142.enter142(service, ctx, prior, service.spec)
        result = dict(ack=ack, transport=ctx.bound(ROOT / (stage + '.transport.json')))
        if stage == 'receive_history':
            result['projection'] = ctx.bound(ROOT / 'project142.json')
    ctx.save(stage + '.done', dict(phase=stage, status='PASS', inventory=a['inventory_sha256'],
                                   item13=a['item13_sha256'], permit=permit_sha, private=result))
    return lock


def one(stage):
    """Exit 0 with done, 2 on any failure. The reason goes to the terminal log without values."""
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    started = time.time()
    code, opens, service = 0, svc.Opens(), None
    try:
        if stage in SEEDS:
            pin = digest(AUTH / (stage + '.json'))
        else:
            c = load(EX / (stage + '.card.json'))
            pin = c['permit_sha256']
            need(c['phase'] == stage, 'card')
            service = svc.Service(c, cards.release()['drive_label'])
        run(stage, pin, service)
    except BaseException as e:
        code = 2
        print('\n'.join(svc.frames(e)), flush=True)
        if STARTED:
            try:
                new(ROOT / (stage + '.stop.json'), dict(status='STOP', phase=stage))
            except BaseException:
                pass
    svc.finish(stage, code, started, opens, service)
    print('EXIT %s %s' % (stage, code), flush=True)
    return code


def passed(stage):
    """The rule between two steps: true exit code 0, a PASS done with that digest, no stop."""
    x = EX / (stage + '.exit.json')
    if not x.is_file():
        return False
    x = load(x)
    try:
        return x['phase'] == stage and x['exit'] == 0 and x['done_sha256'] == cards.done_pin(stage)
    except (cards.Refused, OSError, KeyError):
        return False


def chain():
    """No PC needed after the history arrived. Finished steps are not run again."""
    os.umask(0o077)
    need(os.environ.get('TMUX') and socket.gethostname() == 'arm-a100', 'tmux')
    lock = os.open(ROOT / 'chain.lock', os.O_CREAT | os.O_RDWR, 0o600)
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    for stage in CHAIN:
        if passed(stage):
            print('KEEP ' + stage, flush=True)
            continue
        if stage in SEEDS:
            need(not any(os.path.lexists(ROOT / ('%s.%s.json' % (stage, s))) for s in ('access', 'stop', 'done')),
                 stage + ' was already used')
            wait_card(stage, cards.release()['minimum_free_MiB'])
            cards.forward_permit(stage)
        env = dict(os.environ, CUDA_VISIBLE_DEVICES=MIG if stage in SEEDS else '')
        if stage in SEEDS:
            env['CUBLAS_WORKSPACE_CONFIG'] = ':4096:8'
        print('START %s %s' % (stage, time.strftime('%F %T')), flush=True)
        code = subprocess.call([sys.executable, '-I', '-B', str(HERE / 'phase142.py'), stage], env=env)
        print('CHILD %s exit=%s %s' % (stage, code, time.strftime('%F %T')), flush=True)
        if code != 0 or not passed(stage):
            print('CHAIN STOP at ' + stage, flush=True)
            return 2
    print('CHAIN DONE', flush=True)
    return 0


def observe():
    """Read-only: the live device values against the bound pin. No access record, no GPU memory held."""
    sys.path.insert(0, str(CODE))
    from forward142 import PIN142
    obs = Context({}, {}).observe_device142()
    print('JSON ' + json.dumps(dict(obs=obs, equal_to_pin={k: type(obs[k]) is type(v) and obs[k] == v for k, v in PIN142.items()})), flush=True)
    return 0


def try_hold(count):
    """On the real card, no permit and no access record. Must keep the block, must lose it after empty_cache."""
    import torch
    before = memory(section(0))[1]
    hold(count)
    during = memory(section(0))[1]
    torch.cuda.empty_cache()
    out = dict(asked=count, free_before=before, free_held=during, free_after_empty_cache=memory(section(0))[1],
               reserved_after_empty_cache=torch.cuda.memory_reserved(0))
    print('JSON ' + json.dumps(out), flush=True)
    return 0


if __name__ == '__main__':
    if sys.argv[1] == 'try_hold':
        sys.exit(try_hold(int(sys.argv[2])))
    if sys.argv[1] == 'observe':
        sys.exit(observe())
    sys.exit(chain() if sys.argv[1] == 'chain' else one(sys.argv[1]))
