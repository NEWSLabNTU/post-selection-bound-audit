"""Rehearsal for release CL1058 on 241: F-1 (let go after a failed start step) and Z-1 to Z-3 (later segments from a sealed ledger).
rehearse_cl1058.py ROOT(new) PC_TREE MODE        MODE quick | real.  CPU only; every scenario has its own folder and its own stand-in card.
The scene, the released waiters, hand-over and step program are those of rehearse_cl1038.py; its first part (up to its own checks) is executed here."""
import copy
import json
import os
import shutil
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

PC, MODE = Path(sys.argv[2]), sys.argv[3]
sys.path[:0] = [str(PC / 'code/cl1058_rehearsal'), str(PC / 'code/cl1038_rehearsal'), str(PC / 'code/cl1058')]
text = (PC / 'code/cl1038_rehearsal/rehearse_cl1038.py').read_text()
cut = "check('r00_released_bytes'"
assert text.count(cut) == 1
name = "'c38%s_' % tag"
assert text.split(cut)[0].count(name) == 1
exec(compile(text.split(cut)[0].replace(name, "'c58_' + ROOT.parent.name[-2:] + '_%s_' % tag"), 'rehearse_cl1038.py', 'exec'), globals())       # __file__ is this file: stub.py and smi.sh come from this folder
import check_fz as F  # noqa: E402
import make_cl1058 as N  # noqa: E402
allocator = {'expandable_segments:True'}
PEAK = dict(peak_reserved_bytes=22024 * 2 ** 20, context_mib=652, margin_mib=256)


def put(scene, files, script, tag):
    """Writes a generated package into the scene and runs its script."""
    d = scene.r / ('package_' + tag)
    d.mkdir()
    for n, b in files.items():
        (d / n).write_bytes(b)
    return scene.bash(d / script, tag)


class Three(Scene):
    """The scene with seed 08 and with the tool site of the later steps."""
    def __init__(self, tag, **more):
        super().__init__(tag, **more)
        n, rows = 20261008, [dict(name='checkpoint/last.ckpt', sha256=sha(b'ckpt08')), dict(name='configs/womd-s20261008-v1-application-corrected.json', sha256=sha(b'08'))]
        raw = json.dumps(dict(seed=n, files=rows)).encode()
        d = self.r / 'p6/s08'
        d.mkdir()
        (d / 'MANIFEST.json').write_bytes(raw)
        (d / 'LANDING_RECEIPT.json').write_text(json.dumps(dict(status='pass', manifest_sha256=sha(raw))))
        self.man['08'] = d / 'MANIFEST.json'
        self.later_site = dict(self.site, tool=dict(self.tool, session=self.session + 's%s_later'))

    def steps(self, ss, numbers=(1, 2, 3), **change):
        """The released steps of seed ss."""
        d = self.r / ('steps_' + ss)
        if not d.is_dir():
            d.mkdir()
            for n, b in M.seed(dict(self.site, **change), ss, self.man[ss].read_bytes()).items():
                (d / n).write_bytes(b)
            (self.r / ('preflight_s%s_console.txt' % ss)).write_text('PREFLIGHT_PASS {}\nPREFLIGHT_RC 0\n')
        names = {1: 'step_1_pause_241.sh', 2: 'step_2_start_241.sh', 3: 'step_3_resume_241.sh'}
        return [self.bash(d / names[n], 'steps_%s_%d' % (ss, n)) for n in numbers]

    def step_dir(self, ss, n):
        return self.r / ('s%s_main_first_' % ss + {1: '1_pause', 2: '2_start', 3: '3_resume'}[n])

    def let_go(self, attempt):
        rc = put(self, N.let_go(self.site, '07', attempt), 'step_failed_let_go_241.sh', 'let_go_a%d' % attempt)
        d = self.r / ('s07_main_first_failed_let_go_a%d' % attempt)
        return rc, self.ends(d), S.events(d)

    def later(self, ss, before, tag=''):
        return put(self, N.later(self.later_site, ss, self.man[ss].read_bytes(), before), 'step_later_241.sh', 'later_%s%s' % (ss, tag))

    def sealed_main(self, ss='07', chain='waiter_s06_later', **head):
        """Invented records: seed ss's main step completed, the chain before completed, and the two sealed folders they speak of."""
        place = str(self.r / ('sets/s%s_' % ss))
        ref, led = Path(place + 'reference_xy30'), Path(place + 'full_actions')
        sealed(ref, seed=20261000 + int(ss), peak_reserved_bytes=PEAK['peak_reserved_bytes'])
        seal = sha((ref / 'SEAL.json').read_bytes())
        sealed(led, **dict(dict(seed=20261000 + int(ss), kind='formal full-action ledger', reference_seal_sha256=seal), **head))
        seals = {str(f): sha((f / 'SEAL.json').read_bytes()) for f in (ref, led)}
        for d, doc in ((self.step_dir(ss, 2), dict(status='completed', seals=seals)), (self.r / chain, dict(status='completed'))):
            d.mkdir()
            (d / 'EXIT.json').write_text(json.dumps(doc))
        return led

    def later_end(self, ss='07', seconds=400):
        return self.ends(self.r / ('s%s_noise_from_ledger' % ss), seconds)


def nothing_placed(s, ss='07'):
    return not list((s.r / 'RELEASE').glob('*S%s_LATER*' % ss)) and not (s.r / ('waiter_s%s_later' % ss)).exists()


def moved_back(ev):
    return any(e['kind'] == 'moved_back' for e in ev)


# ---- F-1
def fa(tag='fa', fail='s07_reference_xy30'):
    """Seed 07 fails in segment 1 (fa) or 2 (fb): the steps stop, the chain stays held; then the let-go step."""
    s = Three(tag, fail=[fail])
    s.chain()
    s.started(0)
    s.steps('07')
    two, three = s.ends(s.step_dir('07', 2)), s.ends(s.step_dir('07', 3))
    time.sleep(2)
    stood = C.m4(s.events(), 0) == [] and not s.release.exists()
    rc, end, ev = s.let_go(1)
    over = s.ends(s.w)
    names = [r['name'] for r in s.runs()]
    start = S.events(s.step_dir('07', 2))
    digest = sha(s.release.read_bytes())
    check(tag + '_stands_until_the_let_go', two['status'] == three['status'] == 'stopped' and stood, two.get('reason', '')[:110])
    bad = F.f1(start, ev, s.events(), digest)
    check(tag + '_F1', rc == 0 and end['status'] == over['status'] == 'completed' and bad == [], str(bad)[:200])
    check(tag + '_Z3_each_once_no_overlap', F.z3(s.runs()) == [] and names.count(fail) == 1 and len(names) == 12 + (1 if 'reference' in fail else 2), ' '.join(names))
    if tag == 'fa':
        early = copy.deepcopy(ev)
        next(e for e in early if e['kind'] == 'moved_back')['time'] = start[0]['time']
        check('nf1_F1_file_back_while_the_start_step_runs', F.f1(start, early, s.events(), digest) != [], str(F.f1(start, early, s.events(), digest)))
        done = copy.deepcopy(start)
        done[-1]['status'] = 'completed'
        check('nf2_F1_file_back_after_a_completed_start_step', F.f1(done, ev, s.events(), digest) != [])
        twice = s.events() + [e for e in s.events() if e['kind'] == 'segment_start' and e['n'] == 3]
        check('nf3_F1_a_rest_started_twice', F.f1(start, ev, twice, digest) != [])
        check('nf4_F1_another_release_in_place', F.f1(start, ev, s.events(), '7' * 64) != [])


def fb():
    fa('fb', 's07_full_actions')


def fc():
    """Sent while the start step runs: refused, nothing renamed; seed 07 and the chain finish as planned."""
    s = Three('fc', s07_reference_xy30=12)
    s.chain()
    s.started(0)
    s.steps('07')
    assert wait(lambda: any(e['kind'] == 'launch' for e in S.events(s.r / 'waiter_s07')))
    rc, end, ev = s.let_go(1)
    still = not s.release.exists() and Path(str(s.release) + '.held_for_s07').is_file() and S.status(s.step_dir('07', 2)) is None
    check('fc_refused_while_the_start_step_runs', end['status'] == 'stopped' and still and not moved_back(ev), end.get('reason', ''))
    check('fc_everything_goes_on', s.ends(s.w)['status'] == 'completed' and [s.ends(s.step_dir('07', n))['status'] for n in (1, 2, 3)] == ['completed'] * 3 and len(s.runs()) == 14
          and C.m2(s.events(), sha(s.release.read_bytes())) == [] and F.z3(s.runs()) == [])


def fd():
    """Sent after the start step completed and before the resume step: refused, nothing renamed."""
    s = Three('fd')
    s.chain()
    s.started(0)
    subprocess.run(['tmux', 'new-session', '-d', '-s', s.session + 's07_main_first_stand_in', 'sleep 90'], check=True)      # in place of the third step's session
    s.steps('07', (1, 2))
    two = s.ends(s.step_dir('07', 2))
    rc, end, ev = s.let_go(1)
    check('fd_refused_after_a_completed_start_step', two['status'] == 'completed' and end['status'] == 'stopped' and not s.release.exists() and not moved_back(ev), end.get('reason', ''))
    s.steps('07', (3,))
    check('fd_the_resume_step_still_works', s.ends(s.w)['status'] == 'completed' and C.m2(s.events(), sha(s.release.read_bytes())) == [])


def fe():
    """The start step stopped because the hand-over could not start, while segment 1 of seed 07 runs: refused until that waiter has ended."""
    s = Three('fe', s07_reference_xy30=20)
    (s.r / 'handover_s07_main').mkdir()
    s.chain()
    s.started(0)
    s.steps('07')
    two = s.ends(s.step_dir('07', 2))
    rc, one, _ = s.let_go(1)
    check('fe_refused_while_a_program_of_seed_07_is_at_work', two['status'] == one['status'] == 'stopped' and 'still at work' in one['reason'] and not s.release.exists(),
          two.get('reason', '')[:40] + ' / ' + one.get('reason', '')[:60])
    s.ends(s.r / 'waiter_s07')
    rc, end, ev = s.let_go(2)
    check('fe_second_attempt_lets_go', end['status'] == 'completed' and s.ends(s.w)['status'] == 'completed' and F.f1(S.events(s.step_dir('07', 2)), ev, s.events(), sha(s.release.read_bytes())) == []
          and F.z3(s.runs()) == [])


# ---- Z
def za():
    """All three seeds.  The later steps of seeds 07 and 08 are started first; seed 08's main steps come during the last segment of seed 06's chain."""
    s = Three('za', seconds=1., s06_N1b_a3=16)
    s.chain()
    s.started(0)
    s.steps('07')
    check('za_scripts', s.later('07', 'waiter_s06_later') == 0 and s.later('08', 'waiter_s07_later') == 0)
    check('za_a_second_start_is_refused', s.later('07', 'waiter_s06_later', '_again') == 2)
    wait(lambda: any(e['kind'] == 'segment_start' and e['n'] == 11 for e in s.events()), 400)
    s.steps('08')
    s.ends(s.r / 'waiter_s08_later', 900)
    runs = s.runs()
    asked = datetime.datetime.fromisoformat(next(e for e in S.events(s.step_dir('08', 1)) if e['kind'] == 'moved_aside')['time']).timestamp()
    names = [r['name'] for r in runs]
    noise = [n[4:] for n in names if n.startswith('s06_')][1:]
    want = ['s06_full_actions', 's07_reference_xy30', 's07_full_actions'] + ['s06_' + n for n in noise] + ['s08_reference_xy30', 's08_full_actions'] + ['s07_' + n for n in noise] + ['s08_' + n for n in noise]
    check('za_order_of_38_runs', len(names) == 38 and names == want, ' '.join(n[1:] for n in names))
    check('za_Z3', F.z3(runs) == [], str(F.z3(runs))[:200])
    check('za_M1_seed_08', C.m1(runs, asked, 20261008) == [], str(C.m1(runs, asked, 20261008))[:200])
    waited = [e['others_at_work'] for e in S.events(s.r / 's07_noise_from_ledger') if e['kind'] == 'state' and e.get('others_at_work')]
    check('za_seed_07_waited_for_seed_08s_main_segments', any('s08_main_first_2_start' in x for x in waited), str(waited)[:300])
    old = json.loads((s.r / 'handover_s06/release/RELEASE_P7_S06_LATER.json').read_bytes())
    for ss in ('07', '08'):
        new = json.loads((s.r / ('s%s_noise_from_ledger/release/RELEASE_P7_S%s_LATER.json' % (ss, ss))).read_bytes())
        got = {r['allocator'] for r in runs if r['seed'] == 20261000 + int(ss) and r['segment'] in C.NOISE}
        check('za_Z1_seed_' + ss, F.z1(new, old, got, allocator, PEAK) == [], str(F.z1(new, old, got, allocator, PEAK))[:200])
        led = s.r / ('sets/s%s_full_actions' % ss)
        ex, now, head = json.loads((s.step_dir(ss, 2) / 'EXIT.json').read_bytes()), sha((led / 'SEAL.json').read_bytes()), json.loads((led / 'HEADER.json').read_bytes())
        check('za_Z2_seed_' + ss, F.z2(new, ex, now, head) == [], str(F.z2(new, ex, now, head)))
    for name, change in (('nz1_Z1_windows', lambda d: d['segments'][4].update(windows=5857)), ('nz2_Z1_threshold', lambda d: d['card'].update(min_free_mib=22928)),
                         ('nz3_Z1_code', lambda d: d.update(code_manifest_sha256='3' * 64)), ('nz4_Z1_zero_gates_seal', lambda d: d['segments'][1].update(zero_gates_seal_sha256='4' * 64))):
        altered = copy.deepcopy(new)
        change(altered)
        check(name, len(F.z1(altered, old, allocator, allocator, PEAK)) == 1, str(F.z1(altered, old, allocator, allocator, PEAK)))
    swapped = copy.deepcopy(new)
    swapped['segments'][2], swapped['segments'][3] = swapped['segments'][3], swapped['segments'][2]
    check('nz5_Z1_order', F.z1(swapped, old, allocator, allocator, PEAK) != [], str(F.z1(swapped, old, allocator, allocator, PEAK))[:160])
    check('nz6_Z1_allocator', F.z1(new, old, {None}, allocator, PEAK) == ['another allocator setting'])
    other = dict(new, segments=[dict(p, ledger_seal_sha256='5' * 64) for p in new['segments']])
    check('nz7_Z2_another_seal', F.z2(new, ex, '5' * 64, head) != [] and F.z2(other, ex, now, head) != [])
    check('nz8_Z2_ledger_of_another_seed', F.z2(new, ex, now, dict(head, seed=20261007)) != [])
    check('nz9_Z3_a_segment_twice', F.z3(runs + [dict(runs[20], start=runs[-1]['end'] + 1, end=runs[-1]['end'] + 2)]) != [])
    lap = copy.deepcopy(runs)
    lap[20]['start'] = lap[19]['end'] - .01
    check('nz10_Z3_overlap', F.z3(lap) != [], str(F.z3(lap)))


def zb():
    """Seed 08's main steps are set to hold seed 07's later chain and are sent before that chain exists: neither waits for the other for ever."""
    s = Three('zb', seconds=1., s07_zero_gates=10)
    s.sealed_main()
    s.steps('08', chain=str(s.r / 'waiter_s07_later'), chain_release=str(s.r / 'RELEASE/RELEASE_P7_S07_LATER.json'))
    s.later('07', 'waiter_s06_later')
    check('zb_later_step_arms', s.later_end()['status'] == 'completed', s.later_end().get('reason', ''))
    end = s.ends(s.r / 'waiter_s07_later', 400)
    names = [r['name'] for r in s.runs()]
    check('zb_seed_08_after_the_running_segment', end['status'] == 'completed' and names[:4] == ['s07_zero_gates', 's08_reference_xy30', 's08_full_actions', 's07_N1_a0'] and len(names) == 13
          and F.z3(s.runs()) == [], ' '.join(names))


def refuse(tag, why, prepare):
    s = Three(tag[:3])
    prepare(s)
    s.later('07', 'waiter_s06_later')
    end = s.later_end()
    check(tag, end['status'] == 'stopped' and why in end['reason'] and nothing_placed(s) and not s.runs(), end.get('reason', '')[:160])


def reseal(s):
    led = s.sealed_main()
    shutil.rmtree(str(led))
    sealed(led, seed=20261007, kind='formal full-action ledger', reference_seal_sha256=sha((s.r / 'sets/s07_reference_xy30/SEAL.json').read_bytes()), more=1)


def unsealed(s):
    os.chmod(str(s.sealed_main() / 'SEAL.json'), 0o644)


def status_of(which, value):
    def change(s):
        s.sealed_main()
        d = s.step_dir('07', 2) if which == 'main' else s.w
        doc = json.loads((d / 'EXIT.json').read_text())
        (d / 'EXIT.json').write_text(json.dumps(dict(doc, status=value)))
    return change


def zc():
    refuse('zc1_ledger_replaced_after_the_main_step', 'not the one the main step recorded', reseal)
    refuse('zc2_ledger_of_another_seed', 'of another seed', lambda s: s.sealed_main(seed=20261006))
    refuse('zc3_ledger_not_sealed', 'the ledger is not sealed', unsealed)
    refuse('zc4_ledger_from_another_segment_1', 'was not made from this segment 1', lambda s: s.sealed_main(reference_seal_sha256='6' * 64))
    refuse('zc5_main_step_stopped', 'the step that seals the main ledger did not complete', status_of('main', 'stopped'))
    refuse('zc6_chain_before_failed', 'the chain before this one ended with status failed', status_of('chain', 'failed'))


def real():
    """Seed 07: the two main segments by the real programs on 7 invented windows with a stand-in model on the CPU, then the later step with the released
    waiter and the real zero gates and ten positive sets.  As in rehearsal CL1038_03 one line of ref_xy30.py reports a peak on the CPU too."""
    one = ROOT / 'real_1'
    shutil.copytree(str(PC / 'code/p7'), str(one))
    src, line = (one / 'ref_xy30.py').read_text(), 'peak_reserved_bytes=torch.cuda.max_memory_reserved() if cuda else None'
    assert src.count(line) == 1
    (one / 'ref_xy30.py').write_text(src.replace(line, line[:-4] + '22024 * 2 ** 20'))
    two = ROOT / 'real_2'
    shutil.copytree(str(PC / 'code/p7g'), str(two))
    two_sha = write_manifest(two)
    check('r_released_code', two_sha == M.SITE['code_2_manifest'], two_sha)
    source = (PC / 'code/p7g_rehearsal/rehearse_p7g.py').read_text().split('# ---- segment 2 and its R gate')[0]
    assert source.count('seed=20261006, files') == 1
    data, space = ROOT / 'real', dict(__name__='helpers')
    argv, sys.argv = sys.argv, ['x', str(data), str(two), str(PC / 'configs'), str(PC / 'code/p7f'), 'x']
    exec(source.replace('seed=20261006, files', 'seed=20261007, files'), space)
    sys.argv = argv
    run, must, seal = (space[k] for k in ('program', 'must', 'seal'))
    p6, _ = space['landing']('s07', config='configs/womd-s20261007-v1-application-corrected.json')
    before = dict(os.environ)                   # the thread settings of the released waiters
    for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
        os.environ.pop(name, None)
    os.environ['OMP_NUM_THREADS'] = '4'
    ref = must('r_segment_1', run('ref_xy30.py', 's07_reference_xy30', dict(space['REF'], seed=20261007, **p6), one))
    led = must('r_ledger', run('action_ledger.py', 's07_full_actions', dict(space['CACHE'], segment='actions', seed=20261007, device='cpu', reference=str(ref), reference_seal_sha256=seal(ref), **p6)))
    os.environ.clear()
    os.environ.update(before)
    must('r_input_gates', run('noise_wf.py', 'input_gates', dict(space['CACHE'], segment='input_gates', workers=3), PC / 'code/p7f'))
    s = Three('real_card')
    s.r = data
    for n in ('card', 'RELEASE'):
        (data / n).mkdir()
    seals = {str(f): sha((f / 'SEAL.json').read_bytes()) for f in (ref, led)}
    for d, doc in ((data / 's07_main_first_2_start', dict(status='completed', seals=seals)), (data / 'waiter_s06_later', dict(status='completed'))):
        d.mkdir()
        (d / 'EXIT.json').write_text(json.dumps(doc))
    s.later_site.update(p7=str(data), p6=str(data), gates_code=None)
    s.later_site['tool'].update(p7=str(data), p6=str(data), code=str(two), index=space['INDEX'])
    s.man['07'] = data / 's07/MANIFEST.json'
    check('r_script', s.later('07', 'waiter_s06_later') == 0)
    end = s.later_end()
    over = s.ends(data / 'waiter_s07_later', 1500) if end['status'] == 'completed' else dict(status=None)
    rows = S.events(data / 'waiter_s07_later')
    ended = [e for e in rows if e['kind'] == 'segment_end']
    check('r_eleven_segments_sealed', end['status'] == over['status'] == 'completed' and [e['n'] for e in ended] == list(range(11)) and all(e['rc'] == 0 and e['sealed'] for e in ended),
          end.get('reason', '') + ' ' + ' '.join(str(e['wall_seconds']) for e in ended))
    heads = [json.loads((Path(e['output']) / 'HEADER.json').read_bytes()) for e in rows if e['kind'] == 'segment_start']
    check('r_headers', [h['segment'] for h in heads] == ['zero_gates'] + ['positive'] * 10 and len({json.dumps(h['binding'], sort_keys=True) for h in heads}) == 1
          and [(h['set']['method'], h['set']['amplitude_index']) for h in heads[1:]] == [('N1', 0), ('N1b', 0), ('N2', 0), ('N2', 1), ('N1', 1), ('N1b', 1), ('N1', 2), ('N1b', 2), ('N1', 3), ('N1b', 3)])


def still_there():
    found = []
    for p in Path('/proc').iterdir():
        try:
            line = (p / 'cmdline').read_bytes().replace(b'\0', b' ').decode() if p.name.isdigit() else ''
        except (OSError, UnicodeDecodeError):
            continue
        if str(ROOT) in line and int(p.name) != os.getpid() and any(n in line for n in ('waiter.py', 'card_step.py', 'handover.py', 'let_go.py', 'later_step.py', 'stub_', 'real_')):
            found.append(line[:200])
    return found


check('r00_released_bytes', [sha((PC / f).read_bytes())[:8] for f in ('code/p7/waiter.py', 'code/p7g/waiter.py', 'code/handover/handover.py', 'code/handover/make_p7g_release.py',
                                                                      'code/cl1038/card_step.py', 'code/cl1038/make_main_first.py')]
      == ['896d36d0', '62bdb63a', '34315052', 'bd671a83', '2540f4d7', '28a45f7d'])
with ThreadPoolExecutor(4) as pool:
    for job in [pool.submit(fn) for fn in dict(quick=(za, fa, fb, fc, fd, fe, zb, zc), real=(real,))[MODE]]:
        try:
            job.result()
        except Exception as error:
            check('scenario_raised', False, type(error).__name__ + ': ' + str(error)[:400])
wait(lambda: not still_there(), 120)
check('z_no_program_left', still_there() == [], str(still_there())[:600])
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)), flush=True)
