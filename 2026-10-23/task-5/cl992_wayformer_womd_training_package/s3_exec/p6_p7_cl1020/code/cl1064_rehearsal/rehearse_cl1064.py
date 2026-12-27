"""Rehearsal for gate CL1064 section 4 on 241: R-1 to R-7 and X-1 to X-3 on the CPU.  rehearse_cl1064.py ROOT(new) PC_TREE MODE
MODE quick | long (long: scene ca, the caller's connection is closed).  Real: waiter code_p7g, handover.py, make_p7g_release.py, card_step.py, later_step.py,
make_later_release.py, rearm_chain.py with rearm.py, and the scripts their generators write.  Stand-ins: the programs on the card, nvidia-smi, the other user's
memory (others.txt, set here; pids 1 and 2 belong to root).  Every scene has its own folder and tmux names."""
import sys
from pathlib import Path

PC = Path(sys.argv[2])
sys.path[:0] = [str(PC / 'code/cl1038_rehearsal'), str(PC / 'code/cl1055'), str(PC / 'code/cl1058'), str(PC / 'code/cl1064'), str(PC / 'code/cl1064_rehearsal')]
text = (PC / 'code/cl1038_rehearsal/rehearse_cl1038.py').read_text().split("check('r00_released_bytes'")[0]
name = "'c38%s_' % tag"
assert text.count(name) == 1
exec(compile(text.replace(name, "'c64_' + ROOT.parent.name[-2:] + '_%s_' % tag"), 'rehearse_cl1038.py', 'exec'), globals())   # __file__ is this file: its stub.py and smi.sh
import check_chain as R  # noqa: E402
import make_cl1058 as N  # noqa: E402
import make_rearm_chain as G  # noqa: E402
NEED, HOLD = 22944, 4.
SETS = 'zero_gates N1_a0 N1b_a0 N2_a0 N2_a1 N1_a1 N1b_a1 N1_a2 N1b_a2 N1_a3 N1b_a3'.split()


class Guest(Scene):
    def __init__(self, tag, fail=None, others=5000, poll=.5, **special):
        super().__init__(tag, seconds=.5, poll=poll)
        swap(self.r / 'how.json', json.dumps(dict(show=0, seconds=.5, special=special, fail=fail or {})).encode())
        self.others(others)
        self.more = dict(G.MORE, hold_seconds=HOLD, watch_seconds=.3, look_after_seconds=3, session_later=self.session + 's%s_later')
        self.later_site = dict(self.site, tool=dict(self.tool, session=self.session + 's%s_later'))
        self.next = None

    def others(self, mib):
        swap(self.r / 'others.txt', ('1 %d\n2 %d\n' % (mib - 1000, 1000) if mib else '').encode())
        with (self.r / 'TIMELINE.jsonl').open('a') as h:
            h.write(json.dumps(dict(time=time.time(), others=mib)) + '\n')

    def put(self, files, script, tag):
        d = self.r / ('package_' + tag)
        d.mkdir()
        for n, b in files.items():
            (d / n).write_bytes(b)
        assert self.bash(d / script, tag) == 0, tag
        return d / script

    def main_of_07(self, chain=False):
        """Invented records: seed 07's main step completed, with the two sealed folders it speaks of."""
        place = str(self.r / 'sets/s07_')
        ref, led = Path(place + 'reference_xy30'), Path(place + 'full_actions')
        sealed(ref, seed=20261007, peak_reserved_bytes=22024 * 2 ** 20)
        sealed(led, seed=20261007, kind='formal full-action ledger', reference_seal_sha256=sha((ref / 'SEAL.json').read_bytes()))
        docs = [(self.r / 's07_main_first_2_start', dict(status='completed', seals={str(f): sha((f / 'SEAL.json').read_bytes()) for f in (ref, led)}))]
        for d, doc in docs + ([(self.w, dict(status='completed'))] if chain else []):
            d.mkdir()
            (d / 'EXIT.json').write_text(json.dumps(doc))

    def later_07(self):
        """Seed 07's released later step, sent while seed 06's chain runs."""
        self.next = self.put(N.later(self.later_site, '07', self.man['07'].read_bytes(), 'waiter_s06_later'), 'step_later_241.sh', 'later_07')

    def rearm(self, ss='06', name_next=True):
        self.put(G.build(ss, self.site, self.more, self.next.read_text() if self.next and name_next else None), 'step_rearm_chain_241.sh', 'rearm_' + ss)
        return self.r / ('s%s_rearm_chain' % ss)

    def runs_of(self, name):
        return [r for r in self.runs() if r['name'] == name]

    def on_card(self, name, seconds=120):
        f = self.r / 'sets' / name / 'START.json'
        assert wait(lambda: f.is_file() and any((self.r / 'card').iterdir()), seconds), name + ' did not start'
        time.sleep(1.2)

    def kinds(self, ss='06'):
        return [e['kind'] for e in S.events(self.r / ('s%s_rearm_chain' % ss))]

    def until(self, kind, count=1, ss='06', seconds=90):
        assert wait(lambda: self.kinds(ss).count(kind) >= count, seconds), '%s: no %s; %s' % (self.tag, kind, self.kinds(ss))


def all_props(tag, v):
    for n, bad in (('R1', R.r1(v)), ('R2', R.r2(v)), ('R3', R.r3(v, NEED, HOLD)), ('R4', R.r4(v)), ('R5', R.r5(v)), ('R7', R.r7(v))):
        check('%s_%s' % (tag, n), bad == [], str(bad)[:400])


def ca():
    """A positive set in the middle runs out of memory once, with seed 07's later step waiting behind the chain; lows shorter than the hold, then quiet."""
    s = Guest('ca', s06_N2_a1=14)
    s.main_of_07()
    s.chain()
    s.later_07()
    work = s.rearm()
    s.on_card('s06_N2_a1')
    s.others(12000)
    s.until('next_started_again')
    parent = []
    for d in (work, s.w, s.r / 's07_noise_from_ledger'):
        stat = Path('/proc/%d/stat' % S.events(d)[0]['pid']).read_text()
        parent.append(Path('/proc/%s/comm' % stat.rsplit(')', 1)[1].split()[1]).read_text().strip())
    check('ca_R6_children_of_the_tmux_server', all(x.startswith('tmux') for x in parent), str(parent))
    for seconds in (2, 3):
        s.others(4000)
        time.sleep(seconds)
        s.others(12000)
        time.sleep(1.5)
    check('ca_no_start_in_a_low', len(s.runs_of('s06_N2_a1')) == 1 and not any((s.r / 'card').iterdir()) and 'moved_back' not in s.kinds())
    s.others(4000)
    end, chain, after = s.ends(work), s.ends(s.w), s.ends(s.r / 's07_noise_from_ledger')
    seven = s.ends(s.r / 'waiter_s07_later')
    v = R.view(s.r, '06')
    check('ca_ends', [x['status'] for x in (end, chain, after, seven)] == ['completed'] * 4 and end['rearms'] == 1, str((end, after))[:300])
    all_props('ca', v)
    names = [r['name'] for r in sorted(s.runs(), key=lambda r: r['start']) if r['error'] is None]
    want = ['s06_' + x for x in ['full_actions'] + SETS] + ['s07_' + x for x in SETS]
    check('ca_X3_seed_07_follows_once', names == want and (s.r / 's07_noise_from_ledger.stopped_1/EXIT.json').is_file(), ' '.join(names))
    kept = sorted(x.relative_to(s.r).as_posix() for d in (s.r, s.r / 'sets', s.r / 'RELEASE') for x in d.iterdir() if '.failed_1' in x.name)
    check('ca_names_kept', kept == ['RELEASE/RELEASE_P7_S06_LATER.json.failed_1', 'RELEASE/RELEASE_P7_S06_LATER.json.sha256.failed_1', 'sets/s06_N2_a1.failed_1', 'waiter_s06_later.failed_1'], str(kept))

    def bent(change):
        w = copy.deepcopy(v)
        change(w)
        return w
    text = v['lives'][0]['consoles'][5].replace('torch.OutOfMemoryError: CUDA out of memory', 'ValueError: a fault')

    def alone(w):
        [c.update(processes=[p for p in c.get('processes', []) if p['whose'] != 'other']) for c in w['cards'] if c['when'] == 'running']
        [e['seen'].update(compute_pids=[]) for e in w['lives'][0]['rows'] if e.get('seen')]

    def fourth(w):
        one = next(r for r in w['runs'] if r['error'])
        w['runs'] += [dict(one)] * 2
        w['step'] += [e for e in w['step'] if e['kind'] in ('failed',)] * 2

    def again(w):
        r = dict(next(r for r in w['runs'] if r['name'] == 's06_N1_a0'), start=w['runs'][-1]['end'] + 1, end=w['runs'][-1]['end'] + 2)
        w['runs'].append(r)

    def put_back(w):
        w['lives'][1]['release']['segments'].insert(0, w['first']['segments'][4])
    for n, f, w in (('n01_R1_another_error', R.r1, bent(lambda w: w['lives'][0]['consoles'].update({5: text}))), ('n02_R1_a_seal', R.r1, bent(lambda w: w['sealed_failed'].append('s06_N2_a1.failed_1'))),
                    ('n03_R1_no_other_user', R.r1, bent(alone)),
                    ('n04_R2_card_rule', R.r2, bent(lambda w: w['lives'][1]['release']['card'].update(min_free_mib=22928))), ('n05_R2_code', R.r2, bent(lambda w: w['lives'][1]['armed'].update(code_manifest_sha256='3' * 64))),
                    ('n06_R2_failed_folder_gone', R.r2, bent(lambda w: w.update(failed_there=[]))), ('n07_R2_allocator', R.r2, bent(lambda w: w['runs'][-1].update(allocator=None))),
                    ('n08_R3_started_in_a_low', lambda w: R.r3(w, NEED, HOLD), bent(lambda w: w['lives'][1]['launch'].update(time=datetime.datetime.fromtimestamp(w['timeline'][2]['time'] + 1).astimezone().isoformat()))),
                    ('n09_R4_a_fourth_start', R.r4, bent(fourth)), ('n10_R4_no_reading', R.r4, bent(lambda w: next(e for e in w['step'] if e['kind'] == 'failed')['after'].pop('free_mib'))),
                    ('n11_R5_overlap', R.r5, bent(lambda w: sorted(w['every'], key=lambda r: r['start'])[3].update(start=sorted(w['every'], key=lambda r: r['start'])[2]['end'] - .1))),
                    ('n12_R7_a_sealed_segment_in_the_rest', R.r7, bent(put_back)), ('n13_R7_a_sealed_segment_ran_again', R.r7, bent(again)),
                    ('n14_R7_one_parameter_of_the_rest', R.r7, bent(lambda w: w['lives'][1]['params'][2].update(amplitude_index=2))),
                    ('n15_R7_one_parameter_in_the_release', R.r7, bent(lambda w: w['lives'][1]['release']['segments'][3].update(windows=8))),
                    ('n16_R7_a_seal_that_is_not_on_disk', R.r7, bent(lambda w: w['lives'][1]['params'][1].update(ledger_seal_sha256='3' * 64)))):
        check(n, len(f(w)) >= 1, str(f(w))[:200])


def stays(tag, why, s, target, prepare, name='N2_a0'):
    """A failure that is not the one case: the step stops, nothing is renamed, nothing starts again, seed 07's later step stands as it does today."""
    s.main_of_07()
    s.chain()
    s.later_07()
    work = s.rearm()
    prepare(s)
    end = s.ends(work)
    seven = s.ends(s.r / 's07_noise_from_ledger')
    time.sleep(HOLD + 5)
    left = [x.name for d in (s.r, s.r / 'sets', s.r / 'RELEASE') for x in d.iterdir() if '.failed_' in x.name or 'waits_for' in x.name or '.stopped_' in x.name]
    check(tag, end['status'] == 'stopped' and why in end['reason'] and left == [] and len(s.runs_of(target)) == 1 and not any((s.r / 'card').iterdir()) and S.status(s.w) == 'failed'
          and seven['status'] == 'stopped', end.get('reason', '')[:200])


def cb():
    stays('cb_another_failure', 'does not end with an out-of-memory error', Guest('cb', fail=dict(s06_N2_a0='value')), 's06_N2_a0', lambda s: None)


def cc():
    stays('cc_out_of_memory_alone_on_the_card', "no other user's process on the card before", Guest('cc', others=0, fail=dict(s06_N2_a0='oom')), 's06_N2_a0', lambda s: None)


def cs():
    stays('cs_sealed_and_then_out_of_memory', 'left a seal', Guest('cs', fail=dict(s06_N2_a0='seal_then_oom')), 's06_N2_a0', lambda s: None)


def ck():
    def alter(s):
        s.on_card('s06_N2_a0')
        seal = s.r / 'sets/s06_zero_gates/SEAL.json'
        raw = seal.read_bytes()
        os.rename(str(seal), str(seal) + '.old')
        seal.write_bytes(raw + b' ')
        os.chmod(str(seal), 0o444)
        s.others(12000)
    stays('ck_a_seal_on_disk_was_altered', 'is not the one an earlier segment was given', Guest('ck', s06_N2_a0=14), 's06_N2_a0', alter)


def cd():
    """The same segment runs out of memory three times: two further starts, then it stops."""
    s = Guest('cd', s06_N1b_a0=14)
    s.chain()
    work = s.rearm()
    for n in (1, 2, 3):
        assert wait(lambda: len(s.runs_of('s06_N1b_a0')) == n - 1)
        s.on_card('s06_N1b_a0')
        s.others(12000)
        assert wait(lambda: len(s.runs_of('s06_N1b_a0')) == n)
        if n < 3:
            s.until('started_again', n)
            s.others(4000)
    end = s.ends(work)
    s.others(4000)
    time.sleep(HOLD + 3)
    v = R.view(s.r, '06')
    check('cd_stops_after_the_third_failure', end['status'] == 'stopped' and 'failure 3' in end['reason'] and len(v['lives']) == 3 and not v['lives'][2]['kept'], end.get('reason', '')[:120])
    for n, bad in (('R1', R.r1(v)), ('R2', R.r2(v)), ('R3', R.r3(v, NEED, HOLD)), ('R4', R.r4(v)), ('R7', R.r7(v))):
        check('cd_' + n, bad == [], str(bad)[:400])


def cg():
    """The ledger (segment 0), then the zero gates, then the last set run out of memory, each once: references to seals in all positions; seed 07 not yet there."""
    s = Guest('cg', s06_full_actions=10, s06_zero_gates=10, s06_N1b_a3=10)
    s.chain()
    work = s.rearm()
    for n, x in enumerate(('s06_full_actions', 's06_zero_gates', 's06_N1b_a3'), 1):
        s.on_card(x)
        s.others(12000)
        s.until('started_again', n)
        s.others(4000)
        s.until('moved_back', n)
    end, chain, v = s.ends(work), s.ends(s.w), R.view(s.r, '06')
    check('cg_ends', end['status'] == chain['status'] == 'completed' and end['rearms'] == 3 and [len(f['release']['segments']) for f in v['lives']] == [12, 12, 11, 1], str(end)[:200])
    check('cg_the_whole_release_again_is_the_same_file', v['lives'][0]['release_sha256'] == v['lives'][1]['release_sha256'])
    check('cg_one_digest_taken_from_disk', v['lives'][2]['release']['segments'][0]['ledger_seal_sha256'] == v['seals']['s06_full_actions'] and
          v['lives'][2]['release']['segments'][1]['zero_gates_seal_sha256'] == 'SEAL_OF_SEGMENT_0')
    all_props('cg', v)


def ch():
    """The segment runs out of memory while another step holds the release file: the step stops, the file keeps its place."""
    s = Guest('ch', s06_N1_a0=14)
    s.chain()
    work = s.rearm()
    s.on_card('s06_N1_a0')
    os.rename(str(s.release), str(s.release) + '.held_for_s07')
    s.others(12000)
    end = s.ends(work)
    s.others(4000)
    time.sleep(HOLD + 2)
    check('ch_X1_stops_when_another_step_holds_the_release', end['status'] == 'stopped' and 'not in place under its name' in end['reason'] and len(s.runs_of('s06_N1_a0')) == 1
          and Path(str(s.release) + '.held_for_s07').is_file(), end.get('reason', '')[:160])


def ct():
    """The card falls after the release went back and before the waiter starts: the release is taken away again."""
    s = Guest('ct', poll=3, s06_zero_gates=14)
    s.chain()
    work = s.rearm()
    s.on_card('s06_zero_gates')
    s.others(12000)
    s.until('started_again')
    s.others(4000)
    s.until('moved_back')
    s.others(12000)
    s.until('taken_away')
    time.sleep(7)
    quiet = len(s.runs_of('s06_zero_gates')) == 1
    s.others(4000)
    end, chain = s.ends(work), s.ends(s.w)
    check('ct_taken_away_and_given_back', quiet and end['status'] == chain['status'] == 'completed' and s.kinds().count('moved_back') >= 2, ' '.join(s.kinds()))
    all_props('ct', R.view(s.r, '06'))


def cz():
    """Sent after the segment has failed and seed 07's later step has stopped."""
    s = Guest('cz', s06_N1_a1=14)
    s.main_of_07()
    s.chain()
    s.later_07()
    s.on_card('s06_N1_a1')
    s.others(12000)
    s.ends(s.w)
    s.ends(s.r / 's07_noise_from_ledger')
    time.sleep(2)
    work = s.rearm()
    s.until('next_started_again')
    s.others(4000)
    end, seven = s.ends(work), s.ends(s.r / 'waiter_s07_later')
    v = R.view(s.r, '06')
    fail = next(e for e in v['step'] if e['kind'] == 'failed')
    check('cz_sent_after_the_failure', end['status'] == seven['status'] == 'completed' and end['rearms'] == 1 and fail['before'] is None and fail['at_start']['compute_pids'] == [1, 2], str(end)[:160])
    all_props('cz', v)


def cq():
    """No lack of memory: the step ends and has changed nothing; seed 07's later step is not touched."""
    s = Guest('cq')
    s.main_of_07()
    s.chain()
    s.later_07()
    work = s.rearm()
    end, seven = s.ends(work), s.ends(s.r / 'waiter_s07_later')
    left = [x.name for d in (s.r, s.r / 'sets', s.r / 'RELEASE') for x in d.iterdir() if '.failed_' in x.name or '.stopped_' in x.name]
    check('cq_X2_nothing_to_do', end['status'] == seven['status'] == 'completed' and end['rearms'] == 0 and left == [] and len(s.runs()) == 23, str(left))
    check('cq_R5', R.r5(R.view(s.r, '06')) == [])


def cw():
    """Seed 07's chain, started by its released later step; the re-arm step is there before the chain is."""
    s = Guest('cw', s07_N1b_a0=14)
    s.main_of_07(chain=True)
    work = s.rearm('07')
    time.sleep(2)
    s.later_07()
    s.on_card('s07_N1b_a0')
    s.others(12000)
    s.until('started_again', ss='07')
    s.others(4000)
    end, chain, v = s.ends(work), s.ends(s.r / 'waiter_s07_later'), R.view(s.r, '07')
    check('cw_ends', end['status'] == chain['status'] == 'completed' and end['rearms'] == 1 and len(v['lives'][0]['release']['segments']) == 11, str(end)[:160])
    all_props('cw', v)


def co():
    """Seed 07's later step had stopped for another reason: it is left alone, seed 06's chain goes on."""
    s = Guest('co', s06_N1_a0=14)
    s.chain()
    d = s.r / 's07_main_first_2_start'
    d.mkdir()
    (d / 'EXIT.json').write_text(json.dumps(dict(status='stopped')))
    s.later_07()
    s.ends(s.r / 's07_noise_from_ledger')
    work = s.rearm()
    s.on_card('s06_N1_a0')
    s.others(12000)
    s.until('next_left_alone')
    s.others(4000)
    end, chain = s.ends(work), s.ends(s.w)
    check('co_X3_another_reason_is_left_alone', end['status'] == chain['status'] == 'completed' and 'main ledger did not complete' in json.loads((s.r / 's07_noise_from_ledger/EXIT.json').read_text())['reason']
          and not list(s.r.glob('*.stopped_*')), str(s.kinds()))
    all_props('co', R.view(s.r, '06'))


def cp():
    """Sent while a released pause step holds the chain, as seed 07's step 1 does; the chain is let go, and then a segment runs out of memory."""
    s = Guest('cp', s06_N1_a0=3, s06_N2_a0=14)
    for n, x in M.hold(s.site, 'now', 2).items():
        (s.r / n).write_bytes(x)
    s.chain()
    s.started(2)
    s.bash(s.r / 'step_hold_241.sh', 'hold')
    held = s.ends(s.r / 'hold_now')
    work = s.rearm()
    time.sleep(3)
    waits = 'launched' in s.kinds() and 'release_read' not in s.kinds() and not s.release.exists()
    s.bash(s.r / 'step_let_go_241.sh', 'let_go')
    go = s.ends(s.r / 'let_go_now')
    s.on_card('s06_N2_a0')
    s.others(12000)
    s.until('started_again')
    s.others(4000)
    end, chain = s.ends(work), s.ends(s.w)
    check('cp_sent_while_the_chain_is_held', waits and [x['status'] for x in (held, go, end, chain)] == ['completed'] * 4 and end['rearms'] == 1, str((held, go, end))[:300])
    all_props('cp', R.view(s.r, '06'))


def guard(f):
    try:
        f()
    except BaseException as error:
        swap(ROOT / f.__name__ / 'others.txt', b'')
        check('scenario_raised_' + f.__name__, False, type(error).__name__ + ': ' + str(error)[:400])


released = {'p7g/waiter.py': '62bdb63a', 'handover/handover.py': '34315052', 'handover/make_p7g_release.py': 'bd671a83', 'cl1038/card_step.py': '2540f4d7', 'cl1058/later_step.py': '7f0f82bc',
            'cl1058/make_later_release.py': '0c81a413'}
check('r00_released_bytes', all(sha((PC / 'code' / f).read_bytes()).startswith(d) for f, d in released.items()))
scenes = [ca] if MODE == 'long' else [ca, cb, cc, cs, ck, cd, cg, ch, ct, cz, cq, cw, co, cp]
with ThreadPoolExecutor(5) as pool:
    list(pool.map(guard, scenes))
time.sleep(3)
found = []
for q in Path('/proc').iterdir():
    if q.name.isdigit() and int(q.name) != os.getpid():
        try:
            line = (q / 'cmdline').read_bytes().replace(b'\0', b' ').decode(errors='replace')
        except OSError:
            continue
        if str(ROOT) + '/' in line:
            found.append(line[-160:])
check('z_no_program_left', found == [], str(found)[:400])
print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)), flush=True)
