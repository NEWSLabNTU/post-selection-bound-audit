from pathlib import Path
D = Path(__file__).resolve().parents[1]
f = D / 'scripts/rehearsal_p7g_cases.py'
t = (D / 'code/superseded/rehearsal_p7g_cases_a03.py').read_text(encoding='utf-8')
def r(a, b):
    global t
    assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
r("poll_seconds=1, session=session)))", "poll_seconds=1, session=session, allocator='expandable_segments:True')))")
r("time.sleep(5)\ncheck('h14", "time.sleep(5)\ncheck('h19_allocator_setting_reaches_the_waiter', b'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True' in Path('/proc/%d/environ' % events()[0]['pid']).read_bytes().split(b'\\0'))\ncheck('h14")
t += '''
# ---- segment 1 under the other allocator: the first waiter is locked out, the new one starts once
import make_seg1x_release as X  # noqa: E402
FIRST = HAND.parent / 'p7'


def switch(tag, fit, late_fit=False):
    """A root with the first waiter armed as on 241; then the switch script."""
    r = ROOT / tag
    shutil.copytree(str(FIRST), str(r / 'code_s06'))
    (r / 'RELEASE').mkdir()
    (r / 'sets').mkdir()
    man = b''.join(('%s  %s\\n' % (sha(f.read_bytes()), f.relative_to(r / 'code_s06').as_posix())).encode() for f in sorted((r / 'code_s06').rglob('*.py')))
    (r / 'code_s06/CODE_MANIFEST.sha256').write_bytes(man)
    if fit:
        (r / 'FIT.json').write_text('x')
    p = dict(REF, output=str(r / 'sets/s06_reference_xy30'), **real)
    rel = dict(release='first', seed=20261006, code_manifest_sha256=sha(man), card=dict(rule='ours_absent_free', min_free_mib=27536), segments=[p])
    raw = json.dumps(rel).encode()
    (r / 'RELEASE/RELEASE_P7_S06.json').write_bytes(raw)
    (r / 'RELEASE/RELEASE_P7_S06.json.sha256').write_text(sha(raw) + '  RELEASE_P7_S06.json\\n')
    cfg = dict(seed=20261006, gpu_uuid=GPU, fit_exit=str(r / 'FIT.json'), release=str(r / 'RELEASE/RELEASE_P7_S06.json'), work=str(r / 'waiter_s06'), poll_seconds=1, max_polls=300,
               nvidia_smi=str(fake), python=sys.executable, output_root=str(r / 'sets'))
    (r / 'first.json').write_text(json.dumps(cfg))
    first = subprocess.Popen([sys.executable, '-B', '-s', str(r / 'code_s06/waiter.py'), str(r / 'first.json'), sha((r / 'first.json').read_bytes())], stdout=subprocess.DEVNULL)
    until(lambda: (r / 'waiter_s06/events.jsonl').is_file() and len((r / 'waiter_s06/events.jsonl').read_text().splitlines()) > 1)
    site = dict(root=str(r), python=sys.executable, poll_seconds=1, settle_seconds=6, session=session % tag, manifest=sha(man), old_waiter='waiter_s06')
    files = X.build(rel, cfg, 22800, site)
    for n, b in files.items():
        (ROOT / (tag + '_' + n)).write_bytes(b)
    got = subprocess.run(['bash', str(ROOT / (tag + '_switch_241.sh'))], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r, first, got.returncode, got.stdout.decode()


def kinds(path):
    return [json.loads(x)['kind'] for x in path.read_text().splitlines()]


card.write_text('1|22799|0\\n')
r, first, rc, text = switch('seg1a', fit=False)
check('s01_switch_places_and_arms', rc == 0 and 'STOP' not in text and 'PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True' in text, text[-700:] if rc or 'STOP' in text else '')
(r / 'FIT.json').write_text('x')
time.sleep(5)
check('s02_one_mib_below_waits', 'launch' not in kinds(r / 'waiter_s06_x/events.jsonl'))
card.write_text('1|32000|0\\n')                           # now both thresholds hold: only the new waiter may start
until(lambda: (r / 'waiter_s06_x/EXIT.json').is_file())
time.sleep(5)
check('s03_new_waiter_sealed_segment_1', read(r / 'waiter_s06_x/EXIT.json')['status'] == 'completed' and (r / 'sets/s06_reference_xy30/SEAL.json').is_file())
check('s04_first_waiter_never_started', 'launch' not in kinds(r / 'waiter_s06/events.jsonl') and first.poll() is None)
os.rename(str(r / 'RELEASE/RELEASE_P7_S06.json.first_waiter'), str(r / 'RELEASE/RELEASE_P7_S06.json'))
os.rename(str(r / 'RELEASE/RELEASE_P7_S06.json.sha256.first_waiter'), str(r / 'RELEASE/RELEASE_P7_S06.json.sha256'))
before = seal(r / 'sets/s06_reference_xy30')
until(lambda: first.poll() is not None, 60)
check('s05_second_lock_the_output_folder', first.poll() == 1 and seal(r / 'sets/s06_reference_xy30') == before)
r, first, rc, text = switch('seg1b', fit=True)               # the first waiter is already running segment 1
check('s06_switch_refuses_after_a_launch', rc in (2, 3) and 'STOP' in text and not (r / 'waiter_s06_x').exists(), text[-160:].replace(chr(10), ' '))
first.wait(300)
'''
f.write_bytes(t.encode())
m = D / 'scripts/patch_make_rehearsal_p7g.py'
s = m.read_text(encoding='utf-8')
a = '''"part in ('p7f', 'p7g', 'handover')")'''
assert s.count(a) == 1
s = s.replace(a, '''"part in ('p7', 'p7f', 'p7g', 'handover')")''').replace("{'p7g/CODE_MANIFEST.sha256'", "{'handover/make_seg1x_release.py': (H / 'code/make_seg1x_release.py').read_bytes(), 'p7g/CODE_MANIFEST.sha256'")
m.write_bytes(s.encode())
