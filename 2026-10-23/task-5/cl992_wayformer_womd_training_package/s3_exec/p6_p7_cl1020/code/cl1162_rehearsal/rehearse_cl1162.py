"""Rehearsal released by CL1166 section 3: seed 08's sets in another folder than the waiter's (new generators code/cl1162_home).  CPU only, no labels.
rehearse_cl1162.py ROOT(new) PC_TREE
ha    seed 08's three main steps, later step and re-arm step by the new generators; released waiters, hand-over and step programs; stand-ins on the card
hb    the released waiter beside a release with one output outside the new folder
real  the released programs twice on the same 7 invented windows with a stand-in model: sets in the released place, and sets elsewhere; all result files compared"""
import sys
from pathlib import Path

PC = Path(sys.argv[2])
sys.path.insert(0, str(PC / 'code/cl1162_home'))
import card_step, make_cl1058, make_main_first  # noqa: E401,E402,F401    before the older folders get on the path: these are the new generators
cut = (PC / 'code/cl1064_rehearsal/rehearse_cl1064.py').read_text().split('def all_props(')
assert len(cut) == 2 and cut[0].count("'c64_'") == 1
exec(compile(cut[0].replace("'c64_'", "'c62_'"), 'rehearse_cl1064.py', 'exec'), globals())       # Scene and Guest; stub.py and smi.sh of this folder
assert Path(M.__file__).parent.name == Path(N.__file__).parent.name == 'cl1162_home' and G.M is M
old = "(root / 'sets')"
src = (PC / 'code/cl1064_rehearsal/check_chain.py').read_text()
assert src.count(old) == 2
V = dict(__name__='check_chain_elsewhere')
exec(src.replace(old, "Path(lives[0]['release']['segments'][0]['output']).parent"), V)
ALL = ['reference_xy30', 'full_actions'] + SETS


def misplaced(p7, sets, ss):
    """What is wrong about the places: every set of the seed sealed below `sets`, none below the waiter's folder."""
    bad = ['%s is not sealed below the new folder' % n for n in ALL if not (sets / ('s%s_%s' % (ss, n)) / 'SEAL.json').is_file()]
    return bad + ['%s lies in the released place' % d.name for d in sorted((p7 / 'sets').iterdir()) if d.name.startswith('s%s_' % ss)]


class Home(Guest):
    def __init__(self, tag, **special):
        super().__init__(tag, **special)
        self.sets = ROOT.parent / 'elsewhere' / tag / 'sets'
        raw = json.dumps(dict(seed=20261008, files=[dict(name='checkpoint/last.ckpt', sha256=sha(b'ckpt08')), dict(name='configs/womd-s20261008-v1-application-corrected.json', sha256=sha(b'08'))])).encode()
        d = self.r / 'p6/s08'
        d.mkdir()
        (d / 'MANIFEST.json').write_bytes(raw)
        (d / 'LANDING_RECEIPT.json').write_text(json.dumps(dict(status='pass', manifest_sha256=sha(raw))))
        self.man['08'] = d / 'MANIFEST.json'
        before = self.r / 'waiter_s07_later'
        before.mkdir()
        (before / 'EXIT.json').write_text('{"status": "completed"}')
        for site in (self.site, self.later_site):
            site.update(sets=str(self.sets), chain=str(before), chain_release=str(self.r / 'RELEASE/RELEASE_P7_S07_LATER.json'))

    def on_card(self, name, seconds=240):
        f = self.sets / name / 'START.json'
        assert wait(lambda: f.is_file() and any((self.r / 'card').iterdir()), seconds), name + ' did not start'
        time.sleep(1.2)


def ha():
    s = Home('ha', s08_N2_a1=14)
    files = M.seed(s.site, '08', s.man['08'].read_bytes())
    (s.r / 'preflight_s08_console.txt').write_text('PREFLIGHT_PASS {}\nPREFLIGHT_RC 0\n')
    d = s.r / 'steps_08'
    d.mkdir()
    for n, b in files.items():
        (d / n).write_bytes(b)
    check('ha_three_main_steps_sent', [s.bash(d / n, n[:6]) for n in ('step_1_pause_241.sh', 'step_2_start_241.sh', 'step_3_resume_241.sh')] == [0, 0, 0])
    s.put(N.later(s.later_site, '08', s.man['08'].read_bytes(), 'waiter_s07_later'), 'step_later_241.sh', 'later_08')
    work = s.rearm('08')
    s.on_card('s08_N2_a1')
    s.others(12000)
    s.until('started_again', ss='08')
    aside = s.sets / 's08_N2_a1.failed_1'
    check('ha_failed_folder_is_kept_beside_the_sets', (aside / 'FAILED.json').is_file() and not (aside / 'SEAL.json').exists() and not (s.sets / 's08_N2_a1').exists())
    s.others(4000)
    ends = [s.ends(x) for x in (s.r / 's08_main_first_1_pause', s.r / 's08_main_first_2_start', s.r / 's08_main_first_3_resume', s.r / 's08_noise_from_ledger', s.r / 'waiter_s08_later', work)]
    check('ha_everything_completed', [x['status'] for x in ends] == ['completed'] * 6 and ends[-1]['rearms'] == 1, str([x.get('reason', x['status']) for x in ends]))
    names = [r['name'] for r in sorted(s.runs(), key=lambda r: r['start']) if r['error'] is None]
    check('ha_order_of_13_sets', names == ['s08_' + n for n in ALL], ' '.join(names))
    check('ha_all_sets_elsewhere_none_in_the_released_place', misplaced(s.r, s.sets, '08') == [], str(misplaced(s.r, s.sets, '08')))
    v = V['view'](s.r, '08')
    v['runs'] = [r for r in v['runs'] if r['segment'] != 'actions']            # the main ledger is not part of the later chain
    for n, bad in (('R1', V['r1'](v)), ('R2', V['r2'](v)), ('R3', V['r3'](v, NEED, HOLD)), ('R4', V['r4'](v)), ('R5', V['r5'](v)), ('R7', V['r7'](v))):
        check('ha_' + n, bad == [], str(bad)[:400])
    cfg = [json.loads((s.r / n).read_bytes())['output_root'] for n in ('waiter_s08.json', 'waiter_s08_main.json', 'waiter_s08_later.json')]
    check('ha_three_waiters_have_the_new_output_root', cfg == [str(s.sets)] * 3, str(cfg))
    (s.r / 'sets/s08_planted').mkdir()
    os.rename(str(s.sets / 's08_N1_a3/SEAL.json'), str(s.sets / 's08_N1_a3/SEAL.json.away'))
    check('n1_the_place_check_finds_both_faults', len(misplaced(s.r, s.sets, '08')) == 2, str(misplaced(s.r, s.sets, '08')))
    os.rename(str(s.sets / 's08_N1_a3/SEAL.json.away'), str(s.sets / 's08_N1_a3/SEAL.json'))
    # hb: the same release and waiter config, one output in the released place
    doc = json.loads((s.r / 'RELEASE/RELEASE_P7_S08_LATER.json.failed_1').read_bytes())
    conf = json.loads((s.r / 'waiter_s08_later.json').read_bytes())
    for tag, output, want in (('hb_output_in_the_released_place', s.r / 'sets/s08_N1_a3', 'output is outside the P7 folder'), ('hb_dots_out_of_the_folder', s.sets / '../s08_N1_a3', 'output is outside the P7 folder')):
        new = json.loads(json.dumps(doc))
        new['segments'][9]['output'] = str(output)
        raw, rel = json.dumps(new).encode(), s.r / 'RELEASE' / (tag + '.json')
        rel.write_bytes(raw)
        Path(str(rel) + '.sha256').write_text('%s  %s\n' % (sha(raw), rel.name))
        c = json.dumps(dict(conf, release=str(rel), work=str(s.r / tag), max_polls=5)).encode()
        (s.r / (tag + '.json')).write_bytes(c)
        count = len(s.runs())
        rc = subprocess.run([sys.executable, '-B', '-s', str(TWO / 'waiter.py'), str(s.r / (tag + '.json')), sha(c)], stdout=subprocess.DEVNULL, stdin=subprocess.DEVNULL).returncode
        rows = S.events(s.r / tag)
        check(tag, rc == 7 and {e['release'] for e in rows if e['kind'] == 'state'} == {want} and not any(e['kind'] == 'launch' for e in rows) and len(s.runs()) == count, str([e.get('release') for e in rows if e['kind'] == 'state']))


def real_once(tag, elsewhere):
    """As real() of rehearse_cl1058.py, for seed 08, with the sets in the released place or elsewhere."""
    base = ROOT / tag
    base.mkdir()
    one = base / 'code_1'
    shutil.copytree(str(PC / 'code/p7'), str(one))
    text, line = (one / 'ref_xy30.py').read_text(), 'peak_reserved_bytes=torch.cuda.max_memory_reserved() if cuda else None'
    assert text.count(line) == 1
    (one / 'ref_xy30.py').write_text(text.replace(line, line[:-4] + '22024 * 2 ** 20'))
    two = base / 'code_2'
    shutil.copytree(str(PC / 'code/p7g'), str(two))
    check(tag + '_released_code', write_manifest(two) == M.SITE['code_2_manifest'])
    source = (PC / 'code/p7g_rehearsal/rehearse_p7g.py').read_text().split('# ---- segment 2 and its R gate')[0]
    assert source.count('seed=20261006, files') == source.count("SETS = ROOT / 'sets'\n") == 1
    data, space = base / 'p7', dict(__name__='helpers')
    argv, sys.argv = sys.argv, ['x', str(data), str(two), str(PC / 'configs'), str(PC / 'code/p7f'), 'x']
    exec(source.replace('seed=20261006, files', 'seed=20261008, files'), space)
    sys.argv = argv
    run, must, seal = (space[k] for k in ('program', 'must', 'seal'))
    p6, _ = space['landing']('s08', config='configs/womd-s20261008-v1-application-corrected.json')
    place = ROOT.parent / 'elsewhere' / tag / 'sets' if elsewhere else data / 'sets'
    before = dict(os.environ)
    for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
        os.environ.pop(name, None)
    os.environ['OMP_NUM_THREADS'] = '4'
    space['SETS'] = place
    ref = must(tag + '_segment_1', run('ref_xy30.py', 's08_reference_xy30', dict(space['REF'], seed=20261008, **p6), one))
    led = must(tag + '_ledger', run('action_ledger.py', 's08_full_actions', dict(space['CACHE'], segment='actions', seed=20261008, device='cpu', reference=str(ref), reference_seal_sha256=seal(ref), **p6)))
    os.environ.clear()
    os.environ.update(before)
    space['SETS'] = data / 'sets'                       # the input gates stay in the waiter's folder
    must(tag + '_input_gates', run('noise_wf.py', 'input_gates', dict(space['CACHE'], segment='input_gates', workers=3), PC / 'code/p7f'))
    s = Home(tag + '_card')
    s.r = data
    for n in ('card', 'RELEASE'):
        (data / n).mkdir()
    for d, doc in ((data / 's08_main_first_2_start', dict(status='completed', seals={str(f): seal(f) for f in (ref, led)})), (data / 'waiter_s07_later', dict(status='completed'))):
        d.mkdir()
        (d / 'EXIT.json').write_text(json.dumps(doc))
    s.later_site.update(p7=str(data), p6=str(data), gates_code=None, sets=str(place) if elsewhere else None)
    s.later_site['tool'].update(p7=str(data), p6=str(data), code=str(two), index=space['INDEX'])
    s.man['08'] = data / 's08/MANIFEST.json'
    s.put(N.later(s.later_site, '08', s.man['08'].read_bytes(), 'waiter_s07_later'), 'step_later_241.sh', 'later_08')
    end, over = s.ends(data / 's08_noise_from_ledger'), s.ends(data / 'waiter_s08_later', 1500)
    rows = [e for e in S.events(data / 'waiter_s08_later') if e['kind'] == 'segment_end']
    check(tag + '_eleven_segments_sealed', end['status'] == over['status'] == 'completed' and [e['n'] for e in rows] == list(range(11)) and all(e['rc'] == 0 and e['sealed'] for e in rows), end.get('reason', '') + ' ' + ' '.join(str(e['wall_seconds']) for e in rows))
    if elsewhere:
        check(tag + '_places', misplaced(data, place, '08') == [], str(misplaced(data, place, '08')))
    return place, data, {f.relative_to(place).as_posix(): sha(f.read_bytes()) for f in place.rglob('*') if f.is_file() and f.relative_to(place).parts[0].startswith('s08_')}


MAY_DIFFER = {'time', 'finished', 'pid', 'forward_and_write_seconds', 'rows_per_second', 'params_sha256', 'reference_seal_sha256',
              'ledger_seal_sha256', 'zero_gates_seal_sha256', 'input_gates_seal_sha256'}


def leaves(x, at=()):
    if isinstance(x, dict):
        return [y for k in sorted(x) for y in leaves(x[k], at + (k,))]
    if isinstance(x, list):
        return [y for i, v in enumerate(x) for y in leaves(v, at + (i,))]
    return [(at, x)]


def other_fields(a, b):
    """Fields of two records (path, value lists) that differ and are neither a time, a pid nor the digest of a file that holds one; paths are compared after the places were named."""
    if [k for k, _ in a] != [k for k, _ in b]:
        return ['another structure']
    return ['/'.join(map(str, k)) for (k, u), (_, v) in zip(a, b) if u != v and k[0] != 'seconds' and k[-1] not in MAY_DIFFER and not (k[0] == 'files' and k[1] in ('HEADER.json', 'START.json', 'FILES.sha256'))]


def real():
    (pa, da, a), (pb, db, b) = real_once('real_released_place', False), real_once('real_elsewhere', True)
    differ = sorted(n for n in set(a) | set(b) if a.get(n) != b.get(n))
    records = {'START.json', 'HEADER.json', 'SEAL.json', 'FILES.sha256'}
    arrays = [n for n in a if n.endswith(('.npz', '.npy'))]
    check('real_same_file_names', set(a) == set(b), '%d files' % len(a))
    want = ['s08_reference_xy30/%s' % p.name for p in (pa / 's08_reference_xy30').glob('*.npy')]
    for i in pa.glob('s08_*/**/INDEX.json'):
        want += [(i.parent / (r['window_id'] + '.npz')).relative_to(pa).as_posix() for r in json.loads(i.read_bytes())['windows']]
    sets = {n.split('/')[0] for n in arrays}
    check('real_array_files_are_the_ones_the_indexes_list', sorted(arrays) == sorted(want) and sets == {'s08_' + n for n in ALL} - {'s08_zero_gates'}, '%d in %d folders' % (len(arrays), len(sets)))
    check('real_every_array_file_byte_identical', not any(n in differ for n in arrays), '%d array files; %d files differ, named %s' % (len(arrays), len(differ), sorted({n.rsplit('/', 1)[-1] for n in differ})))
    named = lambda f, place, data: leaves(json.loads(f.read_text().replace(str(data / 'sets/input_gates'), '<input gates>').replace(str(place), '<sets>').replace(str(data), '<p7>')))
    bad, some = [], None
    for n in differ:
        if n.endswith('.json'):
            x, y = named(pa / n, pa, da), named(pb / n, pb, db)
            bad += [n + ': ' + k for k in other_fields(x, y)]
            some = (x, y) if n == 's08_N2_a1/START.json' else some
    check('real_records_differ_only_in_times_and_digests', bad == [], str(bad)[:600])
    x, y = some
    moved = [(k, .5 if k[-1] == 'amplitude_index' else v) for k, v in y]
    check('n2_an_altered_field_of_a_record_is_found', [k.rsplit('/', 1)[-1] for k in other_fields(x, moved)] == ['amplitude_index'], str(other_fields(x, moved)))
    check('real_only_records_differ', all(n.rsplit('/', 1)[-1] in records for n in differ), str([n for n in differ if n.rsplit('/', 1)[-1] not in records])[:600])


def guard(f):
    try:
        f()
    except BaseException as error:
        check('scenario_raised_' + f.__name__, False, type(error).__name__ + ': ' + str(error)[:400])


want = {'p7g/waiter.py': '62bdb63a', 'p7/waiter.py': '896d36d0', 'handover/handover.py': '34315052', 'cl1162_home/card_step.py': '2540f4d7', 'cl1162_home/later_step.py': '7f0f82bc', 'cl1162_home/make_main_first.py': '9e7d37e8',
        'cl1162_home/make_main_release.py': '1ed667a7', 'cl1162_home/make_later_release.py': 'ae5bf8bb', 'cl1162_home/make_cl1058.py': 'e1087001', 'cl1064/rearm_chain.py': '1d9e2aa0', 'cl1055/rearm.py': 'e042e9f1'}
check('r00_bytes', all(sha((PC / 'code' / f).read_bytes()).startswith(d) for f, d in want.items()))
guard(ha)
guard(real)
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
