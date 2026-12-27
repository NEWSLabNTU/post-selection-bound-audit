"""On the PC: tests of code/cl1162_home against the released generators and seed 07's released files.  Seed 07's manifest stands in for seed 08's, which does not exist yet.
T1 without "sets", with the released tools embedded: every file is byte for byte the released one of seed 07
T2 the two release tools without "sets": same bytes as the released tools, but for the exact session name in the main one
T3 with "sets" on /home: which values change, in every release, config and script
T4 the comparison of T3 fails when a value that is no path is changed"""
import hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
D = Path(__file__).resolve().parents[1]
NEW, OLD38, OLD58 = D / 'code/cl1162_home', D / 'code/cl1038', D / 'code/cl1058'
sys.path.insert(0, str(NEW))
import make_main_first as M, make_cl1058 as L
assert Path(M.__file__).parent == NEW == Path(L.__file__).parent and L.M is M
MAN, HOME, EVO = D / 'p6_s07/MANIFEST.json', '/home/thsxw/wf_p7_cl1020/sets', M.W + '/sets'
bad = []


def say(name, good, text):
    print('%s %s %s' % (name, 'PASS' if good else 'FAIL', text))
    if not good: bad.append(name)


def both(change, old_tools):
    M.HERE, L.HERE = (OLD38, OLD58) if old_tools else (NEW, NEW)
    return dict(M.build('seed', ['07', MAN], change)), dict(L.build('later', ['07', MAN, 'waiter_s06_later'], change))


main, later = both(None, True)
for what, got, folder in (('main first', main, 's07_main_first'), ('later', later, 's07_later')):
    want = {f.name: f.read_bytes() for f in (D / 'release_cl1058' / folder).iterdir()}
    differ = sorted(n for n in set(got) | set(want) if got.get(n) != want.get(n))
    say('T1 ' + what, not differ, '%d files compared with release_cl1058/%s; different: %s' % (len(want), folder, differ))


def tools(folder38, folder58, change):
    """What the two tools write on the server, here with the code folder of the PC."""
    made = {}
    with tempfile.TemporaryDirectory() as t:
        site = Path(t) / 'SITE.json'
        site.write_text(json.dumps(dict(change, code=str(D / 'code/p7g'), allocator='expandable_segments:True')))
        s = ['%064x' % n for n in (1, 2, 3)]
        for tool, args in ((folder38 / 'make_main_release.py', s[:2]), (folder58 / 'make_later_release.py', s)):
            out = Path(t) / tool.stem
            subprocess.run([sys.executable, '-I', '-B', str(tool), str(out), '07', str(MAN), *args, '22944', '/x/EXIT.json', str(site)], check=True, stdout=subprocess.DEVNULL)
            made.update({tool.stem + '/' + f.name: f.read_bytes() for f in out.iterdir()})
    return made


a, b = tools(OLD38, OLD58, {}), tools(NEW, NEW, {})
lines = [(n, x, y) for n in a for x, y in zip(a[n].splitlines(), b[n].splitlines()) if x != y]
same = set(a) == set(b) and all(len(a[n].splitlines()) == len(b[n].splitlines()) for n in a)
one = len(lines) == 1 and lines[0][0] == 'make_main_release/arm_and_place_241.sh' and lines[0][1].replace(b'-t wfp7_s07_main ', b"-t '=wfp7_s07_main' ") == lines[0][2]
say('T2', same and one, '%d files; lines that differ: %s' % (len(a), [(n, y.decode()) for n, _, y in lines]))


def leaves(x, at=''):
    if isinstance(x, (dict, list)):
        for k, v in (x.items() if isinstance(x, dict) else enumerate(x)): yield from leaves(v, '%s/%s' % (at, k))
    else: yield at, x


def moved(old, new):
    """Changed values that are not just the same path below the other sets folder."""
    p, q = dict(leaves(old)), dict(leaves(new))
    changed = [k for k in sorted(set(p) | set(q)) if p.get(k) != q.get(k)]
    wrong = [k for k in changed if not (isinstance(p.get(k), str) and (p[k] + '/').replace(EVO + '/', HOME + '/', 1).rstrip('/') == q.get(k))]
    return changed, wrong


c = tools(NEW, NEW, dict(sets=HOME))
for n in sorted(x for x in b if x.endswith('.json')):
    if 'release' not in n: continue
    changed, wrong = moved(json.loads(b[n]), json.loads(c[n]))
    print('   %s: changed %s' % (n, sorted({k.rsplit('/', 1)[1] for k in changed})))
    inside = [k for k, v in leaves(json.loads(c[n])) if isinstance(v, str) and 'input_gates' == k.rsplit('/', 1)[1] and not v.startswith(EVO)]
    say('T3 ' + n, changed and not wrong and not inside, '%d values changed, all the same path below %s; others: %s' % (len(changed), HOME, wrong))
rel = json.loads(c['make_later_release/RELEASE_P7_S07_LATER.json'])
w = json.loads(c['make_later_release/WAITER_CONFIG.json'])
say('T3 outputs', all(p['output'].startswith(HOME + '/s07_') for p in rel['segments']) and w['output_root'] == HOME and w['work'].startswith(M.W), 'all %d outputs below the waiter\'s output_root %s; waiter folder stays %s' % (len(rel['segments']), w['output_root'], w['work']))
site = dict(sets=HOME)
base, bl = both(None, False)
home, hl = both(site, False)
DIGESTS = {'tool_sha256'}
for n in ('RELEASE_P7_S07.json', 'WAITER_CONFIG_S07.json', 'PREFLIGHT_PARAMS_S07.json', 'HANDOVER_CONFIG_S07.json', 'STEP_1_PAUSE.json', 'STEP_3_RESUME.json'):
    changed, wrong = moved(json.loads(base[n]), json.loads(home[n]))
    say('T3 ' + n, not wrong, 'changed: %s; others: %s' % (changed, wrong))
changed, wrong = moved(json.loads(base['STEP_2_START.json']), json.loads(home['STEP_2_START.json']))
say('T3 STEP_2_START.json', set(wrong) <= {'/scripts/0/1', '/scripts/1/1'}, 'changed: %s; not paths (digests of the two start scripts): %s' % (changed, wrong))
changed, wrong = moved(json.loads(bl['STEP_LATER.json']), json.loads(hl['STEP_LATER.json']))
say('T3 STEP_LATER.json', changed and not wrong, 'changed: %s; others: %s' % (changed, wrong))
say('T3 SITE.json', json.loads(home['SITE.json']) == dict(json.loads(base['SITE.json']), sets=HOME), home['SITE.json'].decode().replace('\n', ''))
fake = json.loads(c['make_later_release/RELEASE_P7_S07_LATER.json'])
fake['segments'][3]['amplitude_index'] += 1
say('T4', moved(json.loads(b['make_later_release/RELEASE_P7_S07_LATER.json']), fake)[1] == ['/segments/3/amplitude_index'], 'a changed amplitude index is found')
print('RESULT', 'FAIL ' + str(bad) if bad else 'PASS')
sys.exit(bool(bad))
