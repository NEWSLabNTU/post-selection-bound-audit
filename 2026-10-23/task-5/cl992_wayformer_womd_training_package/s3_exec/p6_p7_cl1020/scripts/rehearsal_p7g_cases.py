ref_2mm = bump('ref_2mm', 2e-3, 29)
refused('a03_2mm_at_step_30_of_60', actions('a03', P6, ref_2mm), 'over the first 30 steps')
d = must('a04_2mm_at_step_31_is_sealed', actions('a04', P6, bump('ref_late', 2e-3, 30)))
s0 = read(d / 'S0_COMPARISON.json')
check('a04_all_60_steps_are_reported', s0['passed'] and s0['result']['max_abs_xy30_m'] < 1e-4 and 1.9e-3 < s0['result']['max_abs_xy_m'] < 2.1e-3
      and s0['windows_above_investigate'] == 0 and s0['windows_above_investigate_on_60_steps'] == 1
      and read(d / 'HEADER.json')['s0_against_segment_1']['max_abs_xy_m'] == s0['result']['max_abs_xy_m'], json.dumps(s0['result']))
refused('a05_top1', actions('a05', P6, copy_resealed(ref, 'ref_top1', ['top1.npy'], other_top1)), 'Top-1 changes 1')
check('a06_failed_gate_keeps_its_evidence', read(SETS / 'a03/S0_COMPARISON.json')['passed'] is False and read(SETS / 'a05/S0_COMPARISON.json')['passed'] is False)
d = must('a07_between_the_limits_is_sealed', actions('a07', P6, bump('ref_02mm', 2e-4, 29)))
s0 = read(d / 'S0_COMPARISON.json')
found = s0['investigation'][0]
check('a08_changed_reference_is_not_called_batch', s0['windows_above_investigate'] == 1 and found['ledger_batch_reproduces']
      and not found['segment_1_batch_reproduces'] and not found['batch_is_the_cause'])
p6b, _ = landing('landing_gap7', gap=2e-4, size=7)
d = must('a09_batch_effect_is_sealed', actions('a09', p6b, must('a09_reference', reference('ref_gap7', p6b))))
s0 = read(d / 'S0_COMPARISON.json')
check('a10_batch_effect_is_named', s0['windows_above_investigate'] == 7 and all(x['batch_is_the_cause'] for x in s0['investigation']))

# ---- input gates, run by the folder they were released with, not by this one
gate = must('i01_input_gates_of_the_released_folder', program('noise_wf.py', 'input_gates', dict(CACHE, segment='input_gates', workers=3), OLD))
check('i02_receipt_is_bound_to_that_folder', read(gate / 'HEADER.json')['code_sha256'] == read(HAND / 'CONFIG_SEED_06.json')['input_gates_code_sha256'])
refused('i03_not_run_from_the_new_entry', program('noise_r30.py', 'i03', dict(CACHE, segment='input_gates', workers=3)), 'run from noise_wf.py')


def total(f):
    return sum(f(*SHAPES[x]) for x in ORDER)


KL, N2 = total(lambda k, m: k * m), total(lambda k, m: 1 + k + k * m)


def broken(tag, old, new, file, code=CODE):
    d = ROOT / ('code_' + tag)
    shutil.copytree(str(code), str(d))
    text = (d / file).read_text()
    assert old in text, (tag, old)
    (d / file).write_text(text.replace(old, new))
    return d


# ---- zero gates
E = 'noise_r30.py'
MOD = dict(CACHE, seed=20261006, device='cpu', ledger=str(led), ledger_seal_sha256=seal(led), input_gates=str(gate), input_gates_seal_sha256=seal(gate), **P6)
ZERO = dict(MOD, segment='zero_gates')
zero = must('z01_zero_gates', program(E, 'zero', ZERO))
z = read(zero / 'HEADER.json')
check('z02_counts_by_hand', z['R']['rows'] == KL and z['R']['windows'] == 4 and z['V'] == dict(rows=N2, windows=7) and z['R']['top1_changes'] == 0
      and z['R']['steps_judged'] == 30, json.dumps(z['R']))
old_zero = must('z03_same_gates_with_the_old_folder', program('noise_wf.py', 'zero_old', ZERO, OLD))
check('z04_results_bound_to_the_new_folder', z['binding']['code_sha256'] == z['code_sha256'] != read(old_zero / 'HEADER.json')['code_sha256']
      and {k: v for k, v in z['binding'].items() if k != 'code_sha256'} == {k: v for k, v in read(old_zero / 'HEADER.json')['binding'].items() if k != 'code_sha256'})
CL807 = 'cl807_wayformer_noise_production/code/'
for tag, file, old, new in (('z11_noise_wf_changed', 'noise_wf.py', 'usage: noise_wf', 'Usage: noise_wf'),
                            ('z12_reference_changed', CL807 + 'cl807_reference.py', 'import', ' import'[1:] + ' ')):
    refused(tag, program(E, tag, ZERO, broken(tag, old, new, file)), 'a file the input gates ran with has changed')
g = must('z13_input_gates_of_altered_code', program('noise_wf.py', 'inputs_z13', dict(CACHE, segment='input_gates', workers=3),
                                                    broken('z13', 'usage: noise_wf', 'Usage: noise_wf', 'noise_wf.py', OLD)))
refused('z14_gates_of_altered_code', program(E, 'z14', dict(ZERO, input_gates=str(g), input_gates_seal_sha256=seal(g))), 'other code')
# batches of 58 rows = the last N1 batch of the window with 6 outside objects; 24 steps: first 30 or only later ones
for tag, kind, over in (('z20_2e-4_early_is_investigated', 'look', dict(gap=2e-4)), ('z21_2e-3_at_step_30_is_refused', 'refuse', dict(gap=2e-3, steps=(29, 30))),
                        ('z22_2e-3_from_step_31_is_sealed', 'late', dict(gap=2e-3, steps=(30, 60))), ('z23_top1_change_is_refused', 'refuse', dict(roll=1))):
    p, _ = landing('landing_' + tag, size=58, **over)
    led2 = must(tag + '_ledger', actions('led_' + tag, p, must(tag + '_reference', reference('ref_' + tag, p))))
    got = program(E, tag, dict(ZERO, ledger=str(led2), ledger_seal_sha256=seal(led2), **p))
    if kind == 'refuse':
        refused(tag, got, 'R numerical gate')
        check(tag + '_names_60_steps', 'largest over all 60 steps' in read(got[2] / 'FAILED.json')['message'])
        continue
    z2 = read(must(tag, got) / 'HEADER.json')['R']
    line = max((json.loads(x)['R']['max_abs_xy60_m'] for x in (got[2] / 'WINDOWS.jsonl').read_text().splitlines() if 'R' in json.loads(x)))
    if kind == 'look':
        check(tag + '_count', z2['windows_investigated'] == 1 and 1e-4 < z2['max_abs_xy_m'] < 1e-3, json.dumps(z2))
    else:
        check(tag + '_reports_60_steps', z2['windows_investigated'] == 0 and z2['max_abs_xy_m'] < 1e-4 and 1.9e-3 < z2['max_abs_xy60_m'] < 2.1e-3
              and line == z2['max_abs_xy60_m'], json.dumps(z2))

# ---- positive sets through the new entry: the same predictions as from the rehearsed folder
for m, a in (('N1', 0), ('N1b', 3), ('N2', 1)):
    two = []
    for tag, code, name, zz in (('new', CODE, E, zero), ('old', OLD, 'noise_wf.py', old_zero)):
        x = must('pos_%s_a%d_%s' % (m, a, tag), program(name, 'pos_%s_a%d_%s' % (m, a, tag),
                 dict(MOD, segment='positive', zero_gates=str(zz), zero_gates_seal_sha256=seal(zz), method=m, amplitude_index=a), code))
        two.append([tuple(np.load(str(f))[n].tobytes() for n in ('trajectory', 'probability', 'top1')) for f in sorted((x / 'share').glob('*.npz'))])
    check('pos_%s_a%d_same_bytes' % (m, a), two[0] == two[1] and len(two[0]) == (7 if m == 'N2' else 4))
refused('p10_zero_gates_of_the_old_folder', program(E, 'p10', dict(MOD, segment='positive', zero_gates=str(old_zero), zero_gates_seal_sha256=seal(old_zero),
                                                                 method='N1', amplitude_index=0)), 'another binding')

# ---- hand-over: segment 1's receipt and the input gates -> threshold, release, waiter, twelve segments
import waiter  # noqa: E402
sys.path.insert(0, str(HAND))
import handover  # noqa: E402
GPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
MIB = 2 ** 20
check('h01_threshold', [handover.threshold(x, 652, 256) for x in (26612 * MIB, 26612 * MIB + 1, 26620 * MIB)] == [27520, 27536, 27536])


def peak(path):
    doc = json.loads(path.read_text())
    doc['peak_reserved_bytes'] = 26620 * MIB
    path.write_text(json.dumps(doc))


real, _ = landing('p6/s06', config='configs/womd-s20261006-v1-application-corrected.json')
first = must('h02_segment_1_stand_in', reference('ref_for_handover', real))
DONE = copy_resealed(first, 's06_reference_xy30', ['HEADER.json'], peak)
tool = HAND / 'make_p7g_release.py'
card = ROOT / 'card.txt'
card.write_text('1|27535|0\n')
fake = ROOT / 'nvidia-smi'
fake.write_text('#!/bin/bash\nIFS="|" read p f rc < %s\ncase "$*" in *compute-apps*) for x in $p; do echo $x; done;; *) echo $f;; esac\n' % card)
os.chmod(str(fake), 0o755)
(ROOT / 'FIT_EXIT.json').write_text('never opened')
(ROOT / 'RELEASE').mkdir()
session = 'wfp7_rehearsal_g%s_' % ROOT.parent.name[-2:] + 's%s'
(ROOT / 'site.json').write_text(json.dumps(dict(p6=str(ROOT / 'p6'), p7=str(ROOT), code=str(CODE), python=sys.executable, nvidia_smi=str(fake), device='cpu', windows=7,
                                                index=INDEX, poll_seconds=1, session=session, allocator='expandable_segments:True')))


def hand(tag, code_exit, polls=3, **over):
    d = ROOT / 'handover' / tag
    d.mkdir(parents=True)
    if code_exit is not None:
        (d / 'EXIT.json').write_text(code_exit)
    c = read(HAND / 'CONFIG_SEED_06.json')
    c.update(segment_1_exit=str(d / 'EXIT.json'), reference=str(DONE), input_gates=str(gate), tool=str(tool), p6_manifest=str(ROOT / 'p6/s06/MANIFEST.json'),
             p6_manifest_sha256=real['landing_manifest_sha256'], fit_exit=str(ROOT / 'FIT_EXIT.json'), site=str(ROOT / 'site.json'), work=str(d / 'work'),
             release_out=str(d / 'release'), later_waiter=str(ROOT / 'waiter_s06_later'), poll_seconds=.5, max_polls=polls)
    c.update(over)
    raw = json.dumps(c).encode()
    (d / 'config.json').write_bytes(raw)
    r = subprocess.run([sys.executable, '-B', '-s', str(HAND / 'handover.py'), str(d / 'config.json'), sha(raw)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log = d / 'work/events.jsonl'
    return r.returncode, r.stdout.decode(), [json.loads(x) for x in log.read_text().splitlines()] if log.is_file() else []


def nothing_placed():
    return not list((ROOT / 'RELEASE').iterdir()) and not (ROOT / 'waiter_s06_later').exists()


GOOD = '{"status": "completed", "time": "x"}\n'
for tag, args, code, word in (
        ('h03_no_exit_file_waits', (None,), 7, 'test_end'), ('h04_half_written_exit_file_waits', ('{"status": "comp',), 7, 'test_end'),
        ('h05_segment_1_failed_stops', ('{"status": "failed", "rc": 1}',), 1, 'did not complete')):
    rc, text, ev = hand(tag, *args)
    check(tag, rc == code and word in text and nothing_placed(), text[-200:].replace('\n', ' ') if rc != code else '')
# a copy has mode 0600 until it is made read-only, as the programs do with a seal
rc, text, ev = hand('h07_seal_not_read_only_waits', GOOD)
check('h07_seal_not_read_only_waits', rc == 7 and nothing_placed())
os.chmod(str(DONE / 'SEAL.json'), 0o444)
loose = ROOT / 'sets/unsealed'
loose.mkdir()
(loose / 'SEAL.json').write_text('{}')
os.chmod(str(loose / 'SEAL.json'), 0o600)
rc, text, ev = hand('h06_input_gates_not_sealed_waits', GOOD, input_gates=str(loose))
check('h06_input_gates_not_sealed_waits', rc == 7 and nothing_placed())
for tag, over, word in (('h08_input_gates_of_other_code', dict(input_gates=str(g)), 'other code'), ('h09_tool_differs', dict(tool_sha256='0' * 64), 'tool differs'),
                        ('h10_no_peak', dict(reference=str(first)), 'no peak'), ('h11_other_seed', dict(seed=20261007), 'another seed')):
    rc, text, ev = hand(tag, GOOD, **over)
    check(tag, rc == 1 and word in text and nothing_placed(), ev[-1].get('reason', '')[:90])
rc, text, ev = hand('h12', GOOD)
out = ROOT / 'handover/h12'
check('h12_places_and_arms', rc == 0 and ev[-1]['kind'] == 'done', text[-600:] if rc else '')
if rc:
    print((out / 'work/make_console.txt').read_text()[-1500:] if (out / 'work/make_console.txt').exists() else '')
    print((out / 'work/arm_console.txt').read_text()[-1500:] if (out / 'work/arm_console.txt').exists() else '')
    print('RESULT FAIL')
    sys.exit(1)
rel = read(ROOT / 'RELEASE/RELEASE_P7_S06_LATER.json')
check('h13_release', rel['card']['min_free_mib'] == 27536 and rel['release'].endswith('allocator expandable_segments:True') and [(s['segment'], s.get('method'), s.get('amplitude_index')) for s in rel['segments']]
      == [('actions', None, None), ('zero_gates', None, None)] + [('positive', m, a) for m, a in (('N1', 0), ('N1b', 0), ('N2', 0), ('N2', 1), ('N1', 1), ('N1b', 1),
                                                                                                  ('N1', 2), ('N1b', 2), ('N1', 3), ('N1b', 3))])
W = ROOT / 'waiter_s06_later'


def events():
    return [json.loads(x) for x in (W / 'events.jsonl').read_text().splitlines()]


def until(test, seconds=300):
    end = time.monotonic() + seconds
    while not test() and time.monotonic() < end:
        time.sleep(.1)
    return test()


time.sleep(5)
check('h19_allocator_setting_reaches_the_waiter', b'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True' in Path('/proc/%d/environ' % events()[0]['pid']).read_bytes().split(b'\0'))
check('h14_one_mib_below_waits', 'launch' not in [e['kind'] for e in events()] and not (SETS / 's06_full_actions').exists())
card.write_text('1|27536|0\n')
# the release is moved aside while segment 2 of the twelve runs, and moved back 8 s after that segment has ended
until(lambda: (W / 'params_01_zero_gates.json').exists())
names = ['RELEASE_P7_S06_LATER.json', 'RELEASE_P7_S06_LATER.json.sha256']
(ROOT / 'ASIDE').mkdir()
for n in names:
    os.rename(str(ROOT / 'RELEASE' / n), str(ROOT / 'ASIDE' / n))
until(lambda: [e['kind'] for e in events()].count('segment_end') == 2)
time.sleep(8)
check('h15_release_moved_aside_holds_the_next_segment', [e['kind'] for e in events()].count('segment_start') == 2 and (SETS / 's06_zero_gates/SEAL.json').is_file()
      and events()[-1]['kind'] == 'state' and events()[-1]['release'] == 'no release file with sidecar')
for n in names:
    os.rename(str(ROOT / 'ASIDE' / n), str(ROOT / 'RELEASE' / n))
until(lambda: (W / 'EXIT.json').exists(), 900)
time.sleep(1)
ev = events()
check('h16_twelve_segments_sealed', read(W / 'EXIT.json')['status'] == 'completed' and [e['sealed'] for e in ev if e['kind'] == 'segment_end'] == [True] * 12)
# the armed waiter runs with 4 threads and this rehearsal with 1; on a CPU that moves last digits, so the direct run repeats the waiter's setting
before = dict(os.environ)
for name in ('OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ.pop(name, None)
os.environ['OMP_NUM_THREADS'] = '4'
must('h17_direct_run_with_4_threads', program(E, 'pos_N2_a1_4t', dict(MOD, segment='positive', zero_gates=str(zero), zero_gates_seal_sha256=seal(zero), method='N2', amplitude_index=1)))
os.environ.clear()
os.environ.update(before)
x, y = ([np.load(str(f))['trajectory'].tobytes() for f in sorted((SETS / n / 'share').glob('*.npz'))] for n in ('s06_N2_a1', 'pos_N2_a1_4t'))
check('h17_same_predictions_as_the_direct_run', len(x) == 7 and x == y)
rc, text, ev = hand('h18', GOOD)
check('h18_second_handover_places_nothing_again', rc == 1 and 'arm ended' in text)


#WAITER_PART#
a = dict(CACHE, segment='actions', seed=20261006, device='cpu', reference=str(ref_2mm), reference_seal_sha256=seal(ref_2mm), output=str(SETS / 'w11_s0'), **P6)
d, cmd = scene('w11', [a, dict(ZERO, ledger=a['output'], ledger_seal_sha256='SEAL_OF_SEGMENT_0', output=str(SETS / 'w11_s1'))])
rc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT).returncode
check('w11_failed_gate_stops_the_chain', rc == 1 and json.loads((d / 'work/events.jsonl').read_text().splitlines()[-1])['kind'] == 'stopped' and not (SETS / 'w11_s1').exists())

