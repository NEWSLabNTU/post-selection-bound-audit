"""Rehearsal for dispatch CL1055 on 241: R-1 to R-6 on the CPU.  rehearse_cl1055.py ROOT(new) PC_TREE MODE       MODE quick | long (long: case ra, the caller's connection is closed)
Real: waiters code_s06 and code_p7g, handover.py, make_p7g_release.py, card_step.py, rearm.py and the script make_rearm.py writes.  Stand-ins: the programs on
the card, nvidia-smi, the other user's memory (others.txt, set here; pids 1 and 2 belong to root).  Every scene has its own folder and tmux names."""
import sys
from pathlib import Path

PC = Path(sys.argv[2])
sys.path[:0] = [str(PC / 'code/cl1038_rehearsal'), str(PC / 'code/cl1055')]
text = (PC / 'code/cl1038_rehearsal/rehearse_cl1038.py').read_text().split("check('r00_released_bytes'")[0]
name = "'c38%s_' % tag"
assert text.count(name) == 1
exec(compile(text.replace(name, "'c55_' + ROOT.parent.name[-2:] + '_%s_' % tag"), 'rehearse_cl1038.py', 'exec'), globals())   # __file__ is this file: its stub.py and smi.sh
import check_rearm as R  # noqa: E402
import make_rearm as G  # noqa: E402
NEED, HOLD = 22928, 4.
LATER = ['s06_' + x for x in ('full_actions zero_gates N1_a0 N1b_a0 N2_a0 N2_a1 N1_a1 N1b_a1 N1_a2 N1b_a2 N1_a3 N1b_a3').split()]


class Guest(Scene):
    """Seed 06 from segment 1 on, as it stands on 241: waiter_s06_x with its release, the hand-over, and the re-arm step."""
    def __init__(self, tag, others=5000, poll=.5, fail=None, hold=HOLD, **special):
        super().__init__(tag, seconds=.5, poll=poll, **dict(dict(s06_reference_xy30=5, s06_full_actions=5), **special))
        how = json.loads((self.r / 'how.json').read_text())
        swap(self.r / 'how.json', json.dumps(dict(how, special=dict(dict(s06_reference_xy30=5, s06_full_actions=5), **special), fail=fail or {})).encode())
        self.others(others)
        self.more = dict(G.MORE, hold_seconds=hold, handover_package=str(self.r / 'handover_s06_package'), session_x=self.session + 's06_x', session_handover=self.session + 's06_handover',
                         session_later=self.session + 's06_later')
        self.x, self.x_release = self.r / 'waiter_s06_x', self.r / 'RELEASE/RELEASE_P7_S06_X.json'

    def others(self, mib):
        rows = '1 %d\n2 %d\n' % (mib - 1000, 1000) if mib else ''
        swap(self.r / 'others.txt', rows.encode())
        with (self.r / 'TIMELINE.jsonl').open('a') as h:
            h.write(json.dumps(dict(time=time.time(), others=mib)) + '\n')

    def arm(self):
        """Segment 1's waiter and the hand-over, started by the same commands as on 241."""
        pkg = self.r / 'handover_s06_package'
        pkg.mkdir()
        for f in ('handover.py', 'make_p7g_release.py'):
            shutil.copyfile(str(PC / 'code/handover' / f), str(pkg / f))
        (pkg / 'SITE.json').write_text(json.dumps(dict(self.tool, session=self.session + 's%s_later')))
        real = json.loads((PC / 'release_handover_s06_x/CONFIG_SEED_06.json').read_bytes())
        raw = json.dumps(dict(real, segment_1_exit=str(self.x / 'EXIT.json'), reference=str(self.r / 'sets/s06_reference_xy30'), input_gates=str(self.r / 'sets/input_gates'),
                              input_gates_code_sha256='stand-in', tool=str(pkg / 'make_p7g_release.py'), p6_manifest=str(self.man['06']), p6_manifest_sha256=sha(self.man['06'].read_bytes()),
                              fit_exit=str(self.r / 'FIT_EXIT.json'), site=str(pkg / 'SITE.json'), work=str(self.r / 'handover_s06'), release_out=str(self.r / 'handover_s06/release'),
                              later_waiter=str(self.w), poll_seconds=.5), indent=1, sort_keys=True).encode()
        (pkg / 'CONFIG_SEED_06.json').write_bytes(raw)
        self.more['handover_config_bytes'] = raw
        doc = json.loads((PC / 'release_seg1x_T22928/RELEASE_P7_S06_X.json').read_bytes())
        doc.update(code_manifest_sha256=ONE_SHA, segments=[dict(doc['segments'][0], output=str(self.r / 'sets/s06_reference_xy30'), device='cpu', windows=7)])
        rel = json.dumps(doc, indent=1, sort_keys=True).encode()
        self.x_release.write_bytes(rel)
        Path(str(self.x_release) + '.sha256').write_text('%s  %s\n' % (sha(rel), self.x_release.name))
        cfg = json.loads((PC / 'release_seg1x_T22928/WAITER_CONFIG_S06_X.json').read_bytes())
        cfg = json.dumps(dict(cfg, fit_exit=str(self.r / 'FIT_EXIT.json'), nvidia_smi=str(self.r / 'smi.sh'), output_root=str(self.r / 'sets'), poll_seconds=self.tool['poll_seconds'],
                              python=sys.executable, release=str(self.x_release), work=str(self.x)), indent=1, sort_keys=True).encode()
        Path(str(self.x) + '.json').write_bytes(cfg)
        c = json.loads(self.make('segment_1')['STEP_REARM.json'])
        for session, command in ((c['session'], c['command'].replace('CONFIG_SHA256', sha(cfg))), (c['handover']['session'], c['handover']['command'])):
            subprocess.run(['tmux', 'new-session', '-d', '-s', session, command], check=True)
        assert wait(lambda: S.events(self.x) and S.events(self.r / 'handover_s06'))

    def make(self, target):
        return G.build(target, self.site, self.more)

    def rearm(self, target='segment_1'):
        d = self.r / ('package_' + target)
        d.mkdir()
        for n, b in self.make(target).items():
            (d / n).write_bytes(b)
        assert self.bash(d / 'step_rearm_241.sh', 'rearm_' + target) == 0
        return self.r / ('s06_rearm_' + target)

    def runs(self, name):
        f = self.r / 'RUNS.jsonl'
        return [r for r in (json.loads(x) for x in f.read_text().splitlines()) if r['name'] == name] if f.is_file() else []

    def on_card(self, seconds=60):
        assert wait(lambda: any((self.r / 'card').iterdir()), seconds), 'nothing started'
        time.sleep(1)                               # long enough for the step's readings

    def kinds(self, target='segment_1'):
        return [e['kind'] for e in S.events(self.r / ('s06_rearm_' + target))]

    def until(self, kind, count=1, target='segment_1', seconds=60):
        assert wait(lambda: self.kinds(target).count(kind) >= count, seconds), '%s: no %s' % (self.tag, kind)

    def view(self, target='segment_1'):
        chain, out = ('waiter_s06_x', 's06_reference_xy30') if target == 'segment_1' else ('waiter_s06_later', 's06_full_actions')
        return R.view(self.r, chain, out, 's06_rearm_' + target)


def all_five(tag, v, want, need=NEED):
    for n, bad in (('R1', R.r1(v)), ('R2', R.r2(v)), ('R3', R.r3(v, need, HOLD)), ('R4', R.r4(v)), ('R5', R.r5(v, want))):
        check('%s_%s' % (tag, n), bad == [], str(bad)[:300])


def parents(folders):
    """The program behind each folder is a child of the tmux server and has no trace of a connection as its parent."""
    out = []
    for d in folders:
        stat = Path('/proc/%d/stat' % S.events(d)[0]['pid']).read_text()
        out.append(Path('/proc/%s/comm' % stat.rsplit(')', 1)[1].split()[1]).read_text().strip())
    return out


def ra():
    """Lack of memory once, then lows shorter than the hold, then quiet: one further start, sealed, and everything after it once."""
    s = Guest('ra', s06_reference_xy30=14)
    s.arm()
    work = s.rearm()
    s.on_card()
    s.others(12000)
    s.until('started_again')
    who = parents([work, s.x, s.r / 'handover_s06'])
    check('ra_R6_children_of_the_tmux_server', all(x.startswith('tmux') for x in who), str(who))
    for seconds in (2, 3):
        s.others(4000)
        time.sleep(seconds)
        s.others(12000)
        time.sleep(1.5)
    check('ra_no_start_in_a_low', len(s.runs('s06_reference_xy30')) == 1 and not any((s.r / 'card').iterdir()) and 'moved_back' not in s.kinds())
    s.others(4000)
    end, chain = s.ends(work), s.ends(s.w)
    v = s.view()
    check('ra_ends', end['status'] == chain['status'] == 'completed' and end['attempts'] == 2, str(end)[:120])
    all_five('ra', v, ['s06_reference_xy30'] + LATER)
    f = S.events(work)
    check('ra_names_kept', next(e for e in f if e['kind'] == 'moved_aside')['kept'] == {str(s.r / x): str(s.r / x) + '.failed_1' for x in ('sets/s06_reference_xy30', 'waiter_s06_x', 'handover_s06')})

    def bent(change):
        w = copy.deepcopy(v)
        change(w)
        return w

    def more(w):
        w['first'].extend([w['first'][0]] * 2)
        w['step'].extend([e for e in w['step'] if e['kind'] in ('launched', 'failed') and e['attempt'] == 1] * 2)
    other = v['tries'][0]['console'].replace('torch.OutOfMemoryError: CUDA out of memory', 'ValueError: a fault')
    for n, f, w in (('n01_R1_another_error', R.r1, bent(lambda w: w['tries'][0].update(console=other))), ('n02_R1_a_seal', R.r1, bent(lambda w: w['tries'][0].update(sealed=True))),
                    ('n03_R1_no_other_user', R.r1, bent(lambda w: [c.update(processes=[p for p in c.get('processes', []) if p['whose'] != 'other']) for c in w['cards'] if c['when'] == 'running'])),
                    ('n04_R2_batch', R.r2, bent(lambda w: w['first'][1].update(params_sha256='3' * 64))), ('n05_R2_code', R.r2, bent(lambda w: w['tries'][1]['armed'].update(code_manifest_sha256='3' * 64))),
                    ('n06_R2_failed_folder_gone', R.r2, bent(lambda w: w['tries'][0].update(kept=False))), ('n07_R2_allocator', R.r2, bent(lambda w: w['first'][1].update(allocator=None))),
                    ('n08_R3_started_on_one_reading', lambda w: R.r3(w, NEED, HOLD), bent(lambda w: w['first'][1].update(start=w['timeline'][2]['time'] + .2))),
                    ('n09_R4_a_fourth_start', R.r4, bent(more)),
                    ('n10_R4_no_reading', R.r4, bent(lambda w: next(e for e in w['step'] if e['kind'] == 'failed')['after'].pop('free_mib'))),
                    ('n11_R5_overlap', lambda w: R.r5(w, ['s06_reference_xy30'] + LATER), bent(lambda w: w['runs'][2].update(start=w['runs'][1]['end'] - .1))),
                    ('n12_R5_no_hand_over', lambda w: R.r5(w, ['s06_reference_xy30'] + LATER), bent(lambda w: w.update(runs=w['runs'][:2])))):
        check(n, len(f(w)) == 1, str(f(w))[:160])


def stays(tag, why, s, prepare=lambda s: None):
    """A failure that is not the one case: the step stops, nothing is renamed, nothing starts again, the hand-over stops as it does today."""
    s.arm()
    work = s.rearm()
    prepare(s)
    end = s.ends(work)
    time.sleep(HOLD + 2)
    left = [x.name for x in list(s.r.iterdir()) + list((s.r / 'sets').iterdir()) + list((s.r / 'RELEASE').iterdir()) if 'failed_' in x.name or 'waits_for' in x.name]
    hand = S.events(s.r / 'handover_s06')[-1]
    check(tag, end['status'] == 'stopped' and why in end['reason'] and left == [] and len(s.runs('s06_reference_xy30')) == 1 and s.x_release.is_file() and hand['kind'] in ('stopped', 'done'), end.get('reason', '')[:160])


def rb():
    stays('rb_another_failure', 'does not end with an out-of-memory error', Guest('rb', fail=dict(s06_reference_xy30='value')))


def rc():
    stays('rc_out_of_memory_alone_on_the_card', "no other user's process on the card before", Guest('rc', others=0, fail=dict(s06_reference_xy30='oom')))


def rn():
    def leave(s):
        s.on_card()
        s.others(0)
    stays('rn_the_other_user_had_left', "no other user's process on the card after", Guest('rn', fail=dict(s06_reference_xy30='oom'), s06_reference_xy30=24), leave)


def rs():
    stays('rs_sealed_and_then_out_of_memory', 'left a seal', Guest('rs', fail=dict(s06_reference_xy30='seal_then_oom')))


def rd():
    """Lack of memory at every start: two further starts, then it stops."""
    s = Guest('rd', s06_reference_xy30=14)
    s.arm()
    work = s.rearm()
    for n in (1, 2, 3):
        s.on_card()
        s.others(12000)
        assert wait(lambda: len(s.runs('s06_reference_xy30')) == n)
        if n < 3:
            s.until('started_again', n)
            s.others(4000)
    end = s.ends(work)
    s.others(4000)
    time.sleep(HOLD + 3)
    v = s.view()
    names = sorted(x.name for x in s.r.iterdir() if x.name.startswith('waiter_s06_x') and x.is_dir())
    check('rd_stops_after_the_third_failure', end['status'] == 'stopped' and 'failure 3' in end['reason'] and len(v['first']) == 3 and names == ['waiter_s06_x', 'waiter_s06_x.failed_1', 'waiter_s06_x.failed_2'],
          end.get('reason', '')[:120])
    all_five('rd', v, [])


def rt():
    """The card falls after the release went back and before the waiter starts: the release is taken away again."""
    s = Guest('rt', poll=3)
    s.arm()
    work = s.rearm()
    s.on_card()
    s.others(12000)
    s.until('started_again')
    s.others(4000)
    s.until('moved_back')
    s.others(12000)
    s.until('taken_away')
    time.sleep(7)
    quiet = len(s.runs('s06_reference_xy30')) == 1
    s.others(4000)
    end, chain = s.ends(work), s.ends(s.w)
    check('rt_taken_away_and_given_back', quiet and end['status'] == chain['status'] == 'completed' and s.kinds().count('moved_back') == 2, ' '.join(s.kinds()))
    all_five('rt', s.view(), ['s06_reference_xy30'] + LATER)


def rl():
    """The ledger, first segment of the later chain, runs out of memory: the second step re-arms the later waiter; the first step has ended by then."""
    s = Guest('rl')
    s.arm()
    one, two = s.rearm(), s.rearm('ledger')
    assert wait(lambda: len(s.runs('s06_reference_xy30')) == 1 and any((s.r / 'card').iterdir()))
    time.sleep(1)
    s.others(12000)
    s.until('started_again', target='ledger')
    s.others(4000)
    ends = [s.ends(x) for x in (one, two, s.w)]
    need = json.loads((s.r / 'RELEASE/RELEASE_P7_S06_LATER.json').read_bytes())['card']['min_free_mib']
    check('rl_ends', [x['status'] for x in ends] == ['completed'] * 3 and ends[0]['attempts'] == 1 and ends[1]['attempts'] == 2, str(ends)[:200])
    all_five('rl', s.view('ledger'), ['s06_reference_xy30'] + LATER, need)


def rh():
    """The ledger runs out of memory while another step holds the release file (the pause step of seed 07 renames it): the re-arm step stops."""
    s = Guest('rh', s06_full_actions=14)
    s.arm()
    s.rearm('ledger')
    s.until('launched', target='ledger')
    time.sleep(1)
    os.rename(str(s.release), str(s.release) + '.held_for_s07')
    s.others(12000)
    end = s.ends(s.r / 's06_rearm_ledger')
    s.others(4000)
    time.sleep(HOLD + 2)
    check('rh_stops_when_another_step_holds_the_release', end['status'] == 'stopped' and 'not in place under its name' in end['reason'] and len(s.runs('s06_full_actions')) == 1
          and Path(str(s.release) + '.held_for_s07').is_file(), end.get('reason', '')[:120])


def rq():
    """No lack of memory at all: the step ends and has changed nothing."""
    s = Guest('rq')
    s.arm()
    end, chain = s.ends(s.rearm()), s.ends(s.w)
    check('rq_nothing_to_do', end['status'] == chain['status'] == 'completed' and end['attempts'] == 1 and 'moved_aside' not in s.kinds())
    check('rq_R5', R.r5(s.view(), ['s06_reference_xy30'] + LATER) == [])


def rz():
    """The step is sent only after the segment has failed and the hand-over has stopped."""
    s = Guest('rz', s06_reference_xy30=14)
    s.arm()
    s.on_card()
    s.others(12000)
    s.ends(s.x)
    time.sleep(3)
    work = s.rearm()
    s.until('started_again')
    s.others(4000)
    end, chain, v = s.ends(work), s.ends(s.w), s.view()
    fail = next(e for e in v['step'] if e['kind'] == 'failed')
    check('rz_sent_after_the_failure', end['status'] == chain['status'] == 'completed' and end['attempts'] == 2 and fail['before'] is None and fail['at_launch']['compute_pids'] == [1, 2]
          and [p['whose'] for p in fail['after']['processes']] == ['other'] * 2, str(end)[:120])
    for n, bad in (('R2', R.r2(v)), ('R3', R.r3(v, NEED, HOLD)), ('R4', R.r4(v)), ('R5', R.r5(v, ['s06_reference_xy30'] + LATER))):
        check('rz_' + n, bad == [], str(bad)[:300])


def guard(f):
    try:
        f()
    except BaseException as error:
        swap(ROOT / f.__name__ / 'others.txt', b'')
        check('scenario_raised_' + f.__name__, False, type(error).__name__ + ': ' + str(error)[:400])


released = {'p7/waiter.py': '896d36d0', 'p7g/waiter.py': '62bdb63a', 'handover/handover.py': '34315052', 'handover/make_p7g_release.py': 'bd671a83', 'cl1038/card_step.py': '2540f4d7'}
check('r00_released_bytes', all(sha((PC / 'code' / f).read_bytes()).startswith(d) for f, d in released.items()))
scenes = [ra] if MODE == 'long' else [ra, rb, rc, rn, rs, rd, rt, rl, rh, rq, rz]
with ThreadPoolExecutor(5) as pool:
    list(pool.map(guard, scenes))
time.sleep(3)
left = []
for q in Path('/proc').iterdir():
    if q.name.isdigit() and int(q.name) != os.getpid():
        try:
            line = (q / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
        except OSError:
            continue
        if str(ROOT) + '/' in line:
            left.append(line[-160:])
check('z_no_program_left', left == [], str(left)[:400])
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)), flush=True)
