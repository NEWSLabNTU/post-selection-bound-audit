"""Rehearsal of dispatch CL1038 on 241: the released waiters, the released hand-over program and the step program run as they are; the segments are stand-ins.
rehearse_cl1038.py ROOT(new) PC_TREE MODE        MODE quick | real | long.  CPU only; every scenario has its own folder and its own stand-in card.
quick: ten scenarios with stand-in programs.  real: seed 07's two main segments with the released programs, invented windows and a stand-in model.
long: a hold of 65 minutes with the production intervals."""
import copy
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT, PC, MODE = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
ROOT.mkdir(parents=True)
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(PC / 'code/cl1038')]
import card_step as S  # noqa: E402
import check_props as C  # noqa: E402
import make_main_first as M  # noqa: E402
ok, lock = [], threading.Lock()


def check(name, good, note=''):
    with lock:
        ok.append(bool(good))
        print('CHECK %-52s %s %s' % (name, 'PASS' if good else 'FAIL', note), flush=True)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def stub_code(real, name, programs):
    """The released waiter bytes beside stand-in programs."""
    d = ROOT / name
    d.mkdir()
    shutil.copyfile(str(real / 'waiter.py'), str(d / 'waiter.py'))
    for p in programs:
        shutil.copyfile(str(HERE / 'stub.py'), str(d / p))
    return d, write_manifest(d)


def write_manifest(d):
    man = b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(d).as_posix())).encode() for f in sorted(d.rglob('*.py')))
    (d / 'CODE_MANIFEST.sha256').write_bytes(man)
    return sha(man)


ONE, ONE_SHA = stub_code(PC / 'code/p7', 'stub_1', ['ref_xy30.py'])
TWO, TWO_SHA = stub_code(PC / 'code/p7g', 'stub_2', ['action_ledger.py', 'noise_r30.py'])


def wait(test, seconds=240):
    end = time.monotonic() + seconds
    while not test() and time.monotonic() < end:
        time.sleep(.05)
    return test()


def sealed(d, **head):
    d.mkdir(parents=True)
    raw = json.dumps(head).encode()
    (d / 'HEADER.json').write_bytes(raw)
    (d / 'SEAL.json').write_text(json.dumps(dict(status='sealed', files={'HEADER.json': dict(sha256=sha(raw))})))
    os.chmod(str(d / 'SEAL.json'), 0o444)


def swap(path, data):
    """Write beside, then rename: a reader sees the old or the new bytes."""
    part = Path(str(path) + '.part')
    part.write_bytes(data)
    os.replace(str(part), str(path))


class Scene:
    """One stand-in P7 folder with seed 06's chain, and the material of seed 07 built by the real package tool."""

    def __init__(self, tag, seconds=2., ledger=14., poll=.5, fail=(), show=0, **special):
        self.tag, self.r, self.show = tag, ROOT / tag, show
        for d in ('', 'card', 'RELEASE', 'sets'):
            (self.r / d).mkdir()
        shutil.copyfile(str(HERE / 'smi.sh'), str(self.r / 'smi.sh'))
        os.chmod(str(self.r / 'smi.sh'), 0o755)
        self.free(30000)
        (self.r / 'FIT_EXIT.json').write_text('never opened')
        self.how(seconds, dict(dict(s06_full_actions=ledger), **special), fail)
        sealed(self.r / 'sets/input_gates', segment='input_gates', code_sha256='stand-in')
        self.man = {}
        for ss in ('06', '07'):
            n = 20261000 + int(ss)
            rows = [dict(name='checkpoint/last.ckpt', sha256=sha(b'ckpt' + ss.encode())), dict(name='configs/womd-s%d-v1-application-corrected.json' % n, sha256=sha(ss.encode()))]
            raw = json.dumps(dict(seed=n, files=rows)).encode()
            d = self.r / 'p6' / ('s' + ss)
            d.mkdir(parents=True)
            (d / 'MANIFEST.json').write_bytes(raw)
            (d / 'LANDING_RECEIPT.json').write_text(json.dumps(dict(status='pass', manifest_sha256=sha(raw))))
            self.man[ss] = d / 'MANIFEST.json'
        self.session = 'c38%s_' % tag
        self.tool = dict(p6=str(self.r / 'p6'), p7=str(self.r), code=str(TWO), python=sys.executable, nvidia_smi=str(self.r / 'smi.sh'), device='cpu', windows=7, poll_seconds=poll,
                         allocator='expandable_segments:True')
        self.site = dict(M.SITE, p7=str(self.r), p6=str(self.r / 'p6'), python=sys.executable, session=self.session, poll_seconds=poll, step_poll_seconds=.2, max_polls=20000,
                         nvidia_smi=str(self.r / 'smi.sh'), code_1=str(ONE), code_1_manifest=ONE_SHA, code_2=str(TWO), code_2_manifest=TWO_SHA, fit_exit=str(self.r / 'FIT_EXIT.json'),
                         chain=str(self.r / 'waiter_s06_later'), chain_release=str(self.r / 'RELEASE/RELEASE_P7_S06_LATER.json'), segment=dict(device='cpu', windows=7),
                         tool=dict(self.tool, session=self.session + 's%s_main'), gates_code='stand-in')
        self.w = self.r / 'waiter_s06_later'
        self.release = self.r / 'RELEASE/RELEASE_P7_S06_LATER.json'
        self.good = None

    def how(self, seconds, special=None, fail=()):
        swap(self.r / 'how.json', json.dumps(dict(show=self.show, seconds=seconds, special=special or {}, fail=list(fail))).encode())

    def free(self, mib):
        swap(self.r / 'free.txt', b'%d\n' % mib)

    def bash(self, script, tag):
        r = subprocess.run(['bash', str(script)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
        (self.r / (tag + '_console.txt')).write_bytes(r.stdout)
        if r.returncode:
            print('SCRIPT %s %s rc %d %s' % (self.tag, tag, r.returncode, r.stdout.decode()[-300:].replace('\n', ' | ')), flush=True)
        return r.returncode

    def chain(self):
        """Seed 06: segment 1 sealed, then the released hand-over program arms the twelve later segments."""
        sealed(self.r / 'sets/s06_reference_xy30', seed=20261006, peak_reserved_bytes=22024 * 2 ** 20)
        self.hand06(True)
        assert wait(lambda: self.events()), 'the chain did not start'
        self.good = wait(lambda: self.release.is_file() and self.release.read_bytes())

    def hand06(self, finished):
        d = self.r / 'waiter_s06_x'
        d.mkdir(exist_ok=True)
        if finished:
            swap(d / 'EXIT.json', b'{"status": "completed"}\n')
        if (self.r / 'handover_s06').exists():
            return
        (self.r / 'site06.json').write_text(json.dumps(dict(self.tool, session=self.session + 's%s_later')))
        c = json.loads(M.K.config('waiter_s06_x', 'x'))
        c.update(segment_1_exit=str(d / 'EXIT.json'), reference=str(self.r / 'sets/s06_reference_xy30'), input_gates=str(self.r / 'sets/input_gates'), input_gates_code_sha256='stand-in',
                 tool=str(PC / 'code/handover/make_p7g_release.py'), p6_manifest=str(self.man['06']), p6_manifest_sha256=sha(self.man['06'].read_bytes()), fit_exit=str(self.r / 'FIT_EXIT.json'),
                 site=str(self.r / 'site06.json'), work=str(self.r / 'handover_s06'), release_out=str(self.r / 'handover_s06/release'), later_waiter=str(self.w), poll_seconds=.3)
        raw = json.dumps(c).encode()
        (self.r / 'hand06.json').write_bytes(raw)
        subprocess.run(['tmux', 'new-session', '-d', '-s', self.session + 'hand06', 'exec %s -B -s %s %s %s' % (sys.executable, PC / 'code/handover/handover.py', self.r / 'hand06.json', sha(raw))], check=True)

    def material(self):
        """The real package tool with this scene's paths."""
        self.out = self.r / 'package'
        self.out.mkdir()
        for n, b in M.seed(self.site, '07', self.man['07'].read_bytes()).items():
            (self.out / n).write_bytes(b)

    def preflight(self):
        (self.r / 'preflight_s07_console.txt').write_text('PREFLIGHT_PASS {}\nPREFLIGHT_RC 0\n')

    def step(self, n):
        return self.bash(self.out / {1: 'step_1_pause_241.sh', 2: 'step_2_start_241.sh', 3: 'step_3_resume_241.sh'}[n], 'step_%d' % n)

    def work(self, n):
        return self.r / ('s07_main_first_' + {1: '1_pause', 2: '2_start', 3: '3_resume'}[n])

    def ends(self, folder, seconds=400):
        wait(lambda: (folder / 'EXIT.json').is_file(), seconds)
        return json.loads((folder / 'EXIT.json').read_text()) if (folder / 'EXIT.json').is_file() else dict(status=None)

    def events(self):
        return S.events(self.w)

    def started(self, n):
        assert wait(lambda: any(e['kind'] == 'segment_start' and e['n'] == n for e in self.events())), 'segment %d did not start' % n

    def runs(self):
        f = self.r / 'RUNS.jsonl'
        return [json.loads(x) for x in f.read_text().splitlines()] if f.is_file() else []

    def moved(self):
        e = next(e for e in S.events(self.work(1)) if e['kind'] == 'moved_aside')
        return datetime.datetime.fromisoformat(e['time']).timestamp(), e

    def finish(self):
        """After the checks: let everything run out, so that no program of the rehearsal stays behind."""
        self.how(.2)
        self.free(30000)
        if self.good:
            Path(str(self.release) + '.sha256').write_text('%s  %s\n' % (sha(self.good), self.release.name))
            swap(self.release, self.good)
            self.ends(self.w)

    def all_good(self, pre, after):
        end = self.ends(self.w)
        ev, runs = self.events(), self.runs()
        digest = sha(self.release.read_bytes()) if self.release.is_file() else None
        at, moved = self.moved()
        names = [r['name'] for r in runs]
        check(pre + '_chain_completed', end['status'] == 'completed' and len(runs) == 14, '%d runs' % len(runs))
        check(pre + '_seed_07_after_segment_%d' % after, self.ends(self.work(1)).get('after_segment') == after and names[after + 1:after + 3] == ['s07_reference_xy30', 's07_full_actions'],
              ' '.join(n[1:] for n in names))
        check(pre + '_M1', C.m1(runs, at, 20261007) == [], str(C.m1(runs, at, 20261007))[:200])
        check(pre + '_M2', C.m2(ev, digest) == [], str(C.m2(ev, digest))[:200])
        check(pre + '_M3', C.m3(runs) == [], str(C.m3(runs))[:200])
        check(pre + '_three_steps_completed', [self.ends(self.work(n))['status'] for n in (1, 2, 3)] == ['completed'] * 3)
        return ev, runs, digest, at


def a():
    """State 2 of the walk: seed 06's action ledger runs."""
    s = Scene('a')
    s.material()
    s.preflight()
    s.chain()
    s.started(0)
    check('a_scripts', [s.step(n) for n in (1, 2, 3)] == [0, 0, 0])
    ev, runs, digest, at = s.all_good('a', 0)
    # altered copies, one change each: the checks must find them
    late = copy.deepcopy(runs)
    late[3]['start'] = late[1]['start'] - .5
    check('n01_M1_a_zero_gate_before_seed_07', len(C.m1(late, at, 20261007)) == 1, str(C.m1(late, at, 20261007))[:110])
    check('n02_M2_a_segment_started_twice', C.m2(ev[:-1] + [e for e in ev if e['kind'] == 'segment_start' and e['n'] == 7] + ev[-1:], digest) != [])
    check('n03_M2_another_release_in_place', C.m2(ev, sha(b'other')) != [])
    lap = copy.deepcopy(runs)
    lap[2]['start'] = lap[1]['end'] - .01
    check('n04_M3_two_runs_overlap', len(C.m3(lap)) == 1, str(C.m3(lap)))
    old = json.loads((s.r / 'handover_s06/release/RELEASE_P7_S06_LATER.json').read_text())
    new = json.loads((s.r / 'handover_s07_main/release/RELEASE_P7_S07_MAIN.json').read_text())
    check('a_seed_07_release_holds_the_ledger_only', [x['segment'] for x in new['segments']] == ['actions'] and new['card'] == old['card'] and new['card']['min_free_mib'] == 22944)
    check('a_M6_allocator_in_every_program', {r['allocator'] for r in runs} == {'expandable_segments:True'})
    one = S.events(s.r / 'waiter_s07')
    check('a_waiter_first_release_last', one[0]['kind'] == 'armed' and one[1].get('release') == C.MISSING)
    check('a_a_second_pause_is_refused', s.step(1) == 2)


def b():
    """State 1 of the walk: the steps are armed before segment 1 of seed 06 has ended."""
    s = Scene('b')
    s.material()
    s.preflight()
    s.hand06(False)
    rc = [s.step(n) for n in (1, 2, 3)]
    time.sleep(3)
    check('b_steps_wait_for_the_chain', rc == [0, 0, 0] and not s.runs() and [S.status(s.work(n)) for n in (1, 2, 3)] == [None] * 3)
    s.chain()
    s.all_good('b', 0)


def c():
    """State 3 of the walk: a positive set runs."""
    s = Scene('c', s06_N2_a0=14)
    s.material()
    s.preflight()
    s.chain()
    s.started(4)
    check('c_scripts', [s.step(n) for n in (1, 2, 3)] == [0, 0, 0])
    s.all_good('c', 4)


def d():
    """The chain waits between two segments because the card has too little free memory."""
    s = Scene('d')
    s.material()
    s.preflight()
    s.chain()
    s.started(2)
    s.free(1000)
    wait(lambda: s.events()[-1]['kind'] == 'state')
    time.sleep(1)
    check('d_scripts', [s.step(n) for n in (1, 2, 3)] == [0, 0, 0])
    wait(lambda: S.status(s.work(1)) is not None)
    during = s.moved()[1]['during_segment']
    check('d_moved_between_segments', during is None, str(during))
    s.free(30000)
    s.all_good('d', 2)


def e():
    """Hold after a named segment, and let go."""
    s = Scene('e')
    for n, x in M.hold(s.site, 'after5', 5).items():
        (s.r / n).write_bytes(x)
    s.chain()
    s.started(1)
    check('e_script', s.bash(s.r / 'step_hold_241.sh', 'hold') == 0)
    got = s.ends(s.r / 'hold_after5')
    time.sleep(6)
    ev = s.events()
    check('e_M4_stands_after_5', got['status'] == 'completed' and got['after_segment'] == 5 and C.m4(ev, 5) == [] and C.m2(ev, sha(s.good), 6) == [], str(C.m4(ev, 5)))
    more = ev[:-1] + [dict(kind='segment_start', n=6), ev[-1]]
    check('n05_M4_segment_6_started', C.m4(more, 5) != [], str(C.m4(more, 5)))
    check('e_let_go', s.bash(s.r / 'step_let_go_241.sh', 'let_go') == 0 and s.ends(s.r / 'let_go_after5')['status'] == 'completed')
    check('e_chain_completed', s.ends(s.w)['status'] == 'completed' and C.m2(s.events(), sha(s.release.read_bytes())) == [] and C.m3(s.runs()) == [])


def f():
    """Control without the steps: seed 07 is ready while seed 06's ledger runs, and the chain goes on as it is released today."""
    s = Scene('f', ledger=3)
    s.chain()
    s.started(0)
    ready = time.time()
    wait(lambda: len(s.runs()) >= 4)
    bad = C.m1(s.runs(), ready, 20261007)
    check('n06_M1_found_in_the_chain_of_today', len(bad) >= 3, str(bad)[:120])
    s.finish()


def g():
    """Seed 07's segment 1 fails: nothing is run again, the chain stays held, the resume step does not let it go."""
    s = Scene('g', fail=['s07_reference_xy30'])
    s.material()
    s.preflight()
    s.chain()
    s.started(0)
    [s.step(n) for n in (1, 2, 3)]
    two, three = s.ends(s.work(2)), s.ends(s.work(3))
    time.sleep(3)
    names = [r['name'] for r in s.runs()]
    check('g_07_fails_and_the_chain_stays_held', two['status'] == three['status'] == 'stopped' and names == ['s06_full_actions', 's07_reference_xy30'] and C.m4(s.events(), 0) == []
          and not s.release.exists(), two.get('reason', '')[:100])
    s.finish()


def h():
    """The release that was moved aside is altered: the resume step refuses; put back by hand with a fitting sidecar the waiter does not go on either."""
    s = Scene('h')
    s.material()
    s.preflight()
    s.chain()
    s.started(0)
    s.step(1)
    s.ends(s.work(1))
    aside = Path(str(s.release) + '.held_for_s07')
    doc = json.loads(aside.read_bytes())
    doc['card']['min_free_mib'] -= 16
    other = json.dumps(doc, indent=1, sort_keys=True).encode()
    aside.write_bytes(other)
    s.step(2)
    s.step(3)
    three = s.ends(s.work(3))
    check('h_resume_refuses_an_altered_release', three['status'] == 'stopped' and 'not the launched release' in three['reason'] and not s.release.exists(), three.get('reason', ''))
    Path(str(s.release) + '.sha256').write_text('%s  %s\n' % (sha(other), s.release.name))
    swap(s.release, other)
    wait(lambda: s.events()[-1].get('release') == 'ok')
    time.sleep(4)
    ev = s.events()
    check('h_the_waiter_does_not_take_another_release', ev[-1]['release'] == 'ok' and ev[-1]['ready'] is False and max(x['n'] for x in ev if x['kind'] == 'segment_start') == 0)
    check('n07_M2_with_the_altered_release', C.m2(ev, sha(s.good), 1) == [] and C.m2(ev, sha(s.release.read_bytes()), 1) != [])
    s.finish()


def i():
    """A hold that comes too late, and a start step without the CPU preflight of seed 07."""
    s = Scene('i', s06_N1b_a0=14)
    s.material()
    (s.r / 'late.sh').write_bytes(M.hold(s.site, 'after1', 1)['step_hold_241.sh'])
    s.chain()
    s.started(3)
    s.bash(s.r / 'late.sh', 'late')
    got = s.ends(s.r / 'hold_after1')
    check('i_hold_after_1_asked_during_3_moves_nothing', got['status'] == 'stopped' and 'has started already' in got['reason'] and s.release.exists(), got.get('reason', ''))
    s.step(1)
    s.step(2)
    two = s.ends(s.work(2))
    check('i_start_without_the_preflight_places_nothing', two['status'] == 'stopped' and not list((s.r / 'RELEASE').glob('*S07*')) and not (s.r / 'waiter_s07').exists(), two.get('reason', '')[:90])
    s.finish()


def j():
    """Control: both releases in place and both waiters see the card free in the same round.  Shows what the card rule alone does."""
    s = Scene('j', ledger=3, show=3)
    s.material()
    s.chain()
    s.started(0)
    s.free(1000)
    wait(lambda: s.events()[-1]['kind'] == 'state')
    pkg = Path(str(s.work(2)) + '_package')
    pkg.mkdir()
    for n in ('WAITER_CONFIG_S07.json', 'RELEASE_P7_S07.json', 'RELEASE_P7_S07.json.sha256'):
        shutil.copyfile(str(s.out / n), str(pkg / n))
    s.bash(s.out / 'arm_segment_1_241.sh', 'arm')
    time.sleep(2)
    s.free(30000)
    wait(lambda: len(s.runs()) >= 4)
    bad = C.m3(s.runs())
    print('SHOWN j_two_waiters_at_once overlaps %d %s' % (len(bad), str(bad)[:120]), flush=True)
    s.finish()
    s.ends(s.r / 'waiter_s07')


def k():
    """M-5, short; the run in mode long holds for 65 minutes."""
    s = Scene('k')
    s.material()
    s.chain()
    s.started(0)
    s.step(1)
    s.ends(s.work(1))
    t = time.time()
    time.sleep(20)
    ev = s.events()
    check('k_M5_held', C.m5(ev, S.alive(ev), S.status(s.w), time.time() - t, 20) == [])
    # the same waiter with one changed field, max_polls: it ends by itself while held, and the check finds that
    cfg = json.loads((s.r / 'waiter_s06_later.json').read_text())
    cfg.update(work=str(s.r / 'waiter_ends'), max_polls=8)
    raw = json.dumps(cfg).encode()
    (s.r / 'ends.json').write_bytes(raw)
    p = subprocess.run([sys.executable, '-B', '-s', str(TWO / 'waiter.py'), str(s.r / 'ends.json'), sha(raw)], stdout=subprocess.DEVNULL)
    ev = S.events(s.r / 'waiter_ends')
    check('n08_M5_a_waiter_that_ends', p.returncode == 7 and C.m5(ev, S.alive(ev), S.status(s.r / 'waiter_ends'), 60, 20) != [], str(C.m5(ev, S.alive(ev), None, 60, 20)))
    s.finish()


def x():
    """Why the step renames only while the waiter is not reading: a rename during a reading can end the waiter."""
    sys.path.insert(0, str(TWO))
    import waiter
    d = ROOT / 'x'
    d.mkdir()
    r = d / 'R.json'
    r.write_text('{}')
    (d / 'R.json.sha256').write_text(sha(b'{}'))
    stop, errors, n = time.monotonic() + 10, 0, 0

    def move():
        while time.monotonic() < stop:
            os.rename(str(r), str(d / 'aside'))
            os.rename(str(d / 'aside'), str(r))
    t = threading.Thread(target=move)
    t.start()
    while time.monotonic() < stop:
        n += 1
        try:
            waiter.release(dict(release=str(r), seed=1, output_root='/'))
        except FileNotFoundError:
            errors += 1
    t.join()
    print('SHOWN x_rename_during_a_reading raises in %d of %d readings' % (errors, n), flush=True)


def long():
    s = Scene('long', poll=15, seconds=30, ledger=60)
    s.site.update(step_poll_seconds=5)
    s.material()
    s.preflight()
    s.chain()
    s.started(0)
    s.step(1)
    s.ends(s.work(1), 900)
    t = s.moved()[0]
    while time.time() - t < 3900:
        time.sleep(20)
    ev = s.events()
    held = time.time() - t
    check('l_M5_held_for_65_minutes', C.m5(ev, S.alive(ev), S.status(s.w), held, 3900) == [], '%.0f s, %d events' % (held, len(ev)))
    s.step(2)
    s.step(3)
    s.all_good('l', 0)


def real():
    """Seed 07's material with the released programs.  One line is changed: the reference program reports a peak of reserved memory on the CPU too, else the
    hand-over stops.  Seed 06's chain is the stand-in one."""
    d = ROOT / 'real_1'
    shutil.copytree(str(PC / 'code/p7'), str(d))
    text = (d / 'ref_xy30.py').read_text()
    line = 'peak_reserved_bytes=torch.cuda.max_memory_reserved() if cuda else None'
    assert text.count(line) == 1
    (d / 'ref_xy30.py').write_text(text.replace(line, line[:-4] + '22024 * 2 ** 20'))
    one_sha = write_manifest(d)
    two = ROOT / 'real_2'
    shutil.copytree(str(PC / 'code/p7g'), str(two))
    two_sha = write_manifest(two)
    check('r_released_code_of_segment_2', two_sha == M.SITE['code_2_manifest'], two_sha)
    source = (PC / 'code/p7g_rehearsal/rehearse_p7g.py').read_text().split('# ---- segment 2 and its R gate')[0]
    assert source.count('seed=20261006, files') == 1
    space = dict(__name__='helpers')
    argv, sys.argv = sys.argv, ['x', str(ROOT / 'data'), str(two), str(PC / 'configs'), 'x', 'x']
    exec(source.replace('seed=20261006, files', 'seed=20261007, files'), space)
    sys.argv = argv
    space['landing']('s07', config='configs/womd-s20261007-v1-application-corrected.json')
    s = Scene('real')
    os.rename(str(s.r / 'p6/s07'), str(s.r / 'p6/stand_in_s07'))
    os.rename(str(ROOT / 'data/s07'), str(s.r / 'p6/s07'))
    (s.r / 'p6/s07/LANDING_RECEIPT.json').write_text(json.dumps(dict(status='pass', manifest_sha256=sha(s.man['07'].read_bytes()))))
    os.rename(str(ROOT / 'data/action_cache'), str(s.r / 'action_cache'))
    s.site.update(code_1=str(d), code_1_manifest=one_sha, code_2=str(two), code_2_manifest=two_sha,
                  segment=dict(device='cpu', windows=7, cache=str(ROOT / 'data/p5.h5'), cache_sha256=sha((ROOT / 'data/p5.h5').read_bytes())))
    s.site['tool'].update(code=str(two), index=space['INDEX'])
    s.material()
    rc = s.bash(s.out / 'preflight_241.sh', 'preflight')
    text = (s.r / 'preflight_s07_console.txt').read_text()
    check('r_preflight_script', rc == 0 and 'PREFLIGHT_PASS' in text and 'PREFLIGHT_RC 0' in text, text[:400].replace('\n', ' '))
    s.chain()
    s.started(0)
    check('r_scripts', [s.step(n) for n in (1, 2, 3)] == [0, 0, 0])
    two_end = s.ends(s.work(2), 900)
    check('r_both_main_segments_sealed', two_end['status'] == 'completed' and len(two_end.get('seals', {})) == 2, two_end.get('reason', ''))
    heads = [json.loads((s.r / 'sets' / n / 'HEADER.json').read_text()) for n in ('s07_reference_xy30', 's07_full_actions')]
    s0 = json.loads((s.r / 'sets/s07_full_actions/S0_COMPARISON.json').read_text())
    check('r_headers_name_seed_07', [x['seed'] for x in heads] == [20261007] * 2 and s0['passed'] and s0['result']['windows'] == 7, json.dumps(s0['result']))
    check('r_chain_completed', s.ends(s.w)['status'] == 'completed' and C.m2(s.events(), sha(s.release.read_bytes())) == [])


def left():
    found = []
    for p in Path('/proc').iterdir():
        try:
            line = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode() if p.name.isdigit() else ''
        except (OSError, UnicodeDecodeError):
            continue
        if str(ROOT) in line and any(n in line for n in ('waiter.py', 'card_step.py', 'handover.py', 'stub_')):
            found.append(line[:200])
    return found


check('r00_released_bytes', [sha((PC / f).read_bytes())[:8] for f in ('code/p7/waiter.py', 'code/p7g/waiter.py', 'code/handover/handover.py', 'code/handover/make_p7g_release.py')]
      == ['896d36d0', '62bdb63a', '34315052', 'bd671a83'])
with ThreadPoolExecutor(4) as pool:
    for job in [pool.submit(fn) for fn in dict(quick=(a, b, c, d, e, f, g, h, i, j, k, x), real=(real,), long=(long,))[MODE]]:
        try:
            job.result()
        except Exception as error:
            check('scenario_raised', False, type(error).__name__ + ': ' + str(error)[:400])
wait(lambda: not left(), 120)
check('z_no_program_left', left() == [], str(left())[:600])
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)), flush=True)
