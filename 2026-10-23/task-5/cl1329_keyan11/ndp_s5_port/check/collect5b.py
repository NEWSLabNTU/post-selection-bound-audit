"""PC only, research 11, 2026-12-22. Version b of collect5.py: outputs in checks_r2; property 2 reads P2_pass_b0_r2.json (the first P2_pass_b0 run died of a PC MemoryError at 18:41, its log kept). Runs every acceptance check of the final PC battery once (outputs exclusive under
<run folder>/checks) and writes one receipt: per check the script, its digest, the expected verdict (a must-fail case
expects FAIL) and the observed verdict.  RESULT: PASS only if every observed verdict equals the expected one.
usage: collect5.py <port folder> <battery folder name, e.g. runs/f4> <out receipt (new)>"""
import hashlib, json, subprocess, sys
from pathlib import Path
HOME = Path(sys.argv[1]).resolve()
R = HOME / sys.argv[2]
out = Path(sys.argv[3])
C = R / 'checks_r2'
C.mkdir()
PY = sys.executable
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows = []


def run(prop, name, script, args, expect, outfile):
    r = subprocess.run([PY, '-I', '-B', str(HOME / 'check' / script), *map(str, args)], cwd=str(HOME),
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = r.stdout.decode('utf8', 'backslashreplace')
    got = 'PASS' if 'RESULT: PASS' in text or '"result": "PASS"' in text else 'FAIL'
    rows.append(dict(prop=prop, case=name, script='check/' + script, script_sha256=sha(HOME / 'check' / script),
                     expect=expect, got=got, rc=r.returncode, output=Path(outfile).relative_to(HOME).as_posix(),
                     output_sha256=sha(outfile) if Path(outfile).exists() else None))


def existing(prop, name, script, path, expect):
    d = json.loads(Path(path).read_bytes())
    rows.append(dict(prop=prop, case=name, script='check/' + script, script_sha256=sha(HOME / 'check' / script),
                     expect=expect, got=d['result'], rc=None, output=Path(path).relative_to(HOME).as_posix(),
                     output_sha256=sha(path)))


ref_old, ref_new = HOME / 'runs/REF_old01_serial_b.json', HOME / 'runs/REF_pc02_serial_b.json'
run(1, 'port alone: old code vs new code, same single-stream path', 'compare5.py',
    [ref_old, ref_new, C / 'P1_ref_old_vs_ref_new.txt'], 'PASS', C / 'P1_ref_old_vs_ref_new.txt')
run(1, 'port + three lanes vs old single stream', 'compare5.py',
    [ref_old, R / 'L3/restricted/DIGESTS.json', C / 'P1_ref_old_vs_L3.txt'], 'PASS', C / 'P1_ref_old_vs_L3.txt')
run(1, 'must fail: group 2 of bucket 1 given the target of group 3', 'compare5.py',
    [ref_old, R / 'swapA/restricted/DIGESTS.json', C / 'P1_ref_old_vs_swapA.txt'], 'FAIL', C / 'P1_ref_old_vs_swapA.txt')
existing(2, 'independent recompute never calls the compiled routine (bucket 0, 7 groups)', 'p2_compiled5.py', R / 'P2_pass_b0_r2.json', 'PASS')
existing(2, 'must fail: compiled routine forced into the independent recompute (bucket 4)', 'p2_compiled5.py', R / 'P2_force_b4.json', 'FAIL')
run(3, 'plan, packets, claims, waiting lane', 'p3_buckets5b.py',
    [HOME / 'pcl04/code', R / 'L3', C / 'P3_L3.json'], 'PASS', C / 'P3_L3.json')
for s in ('bind', 'series', 'reference', 'seed', 'fit_F0-29', 'fit_F0-36-weight6', 'policies', 'joint', 'group_end', 'packet'):
    run(4, 'error injected at %s in lane B' % s, 'p4_fault5.py', [R / ('faultB_' + s), 'B', s, C / ('P4_B_%s.json' % s)],
        'PASS', C / ('P4_B_%s.json' % s))
for s in ('wait_peers', 'verify_peers', 'reduce', 'sink'):
    # the first wait_peers run was stopped earlier by a non-injected fault in lane B (listed under incidents);
    # its repeat, with the projection recorder on lanes A and B, is the one checked
    folder = 'faultC_wait_peers_r2' if s == 'wait_peers' else 'faultC_' + s
    run(4, 'error injected at %s in lane C (%s)' % (s, folder), 'p4_fault5.py', [R / folder, 'C', s, C / ('P4_C_%s.json' % s)],
        'PASS', C / ('P4_C_%s.json' % s))
run(4, 'lane B killed from outside after 45 s (no own record)', 'p4_fault5.py', [R / 'killB', '--killed', 'B', C / 'P4_killB.json'],
    'PASS', C / 'P4_killB.json')
run('T', 'first-group decision: limit 1,200 s, tail 60 s', 'p4_fault5.py', [R / 'budget', '--budget', C / 'P4_budget.json'],
    'PASS', C / 'P4_budget.json')
for p in ('nl04', 'pcl04'):
    existing('S', 'static and partial checks of the 241-side files, package %s' % p, 'static5.py',
             HOME / ('runs/static/STATIC_%s.json' % p), 'PASS')
ok = all(r['expect'] == r['got'] for r in rows)
lines = ['NDPNet S5 port, PC battery receipt. battery %s' % R.relative_to(HOME).as_posix()]
for r in rows:
    lines.append('%s | %s | %s %s | expect %s | got %s | %s | %s %s' % (
        r['prop'], r['case'], r['script'], r['script_sha256'], r['expect'], r['got'],
        'ok' if r['expect'] == r['got'] else 'WRONG', r['output'], r['output_sha256']))
lines.append('checks: %d, as expected: %d' % (len(rows), sum(r['expect'] == r['got'] for r in rows)))
# Every fault record of the battery that was not injected by a hook, and every projection recorder line: nothing hidden.
lines.append('incidents (fault records not injected by a hook; swapA is the intended must-fail case):')
for log in sorted(R.glob('*/admin/*.log.jsonl')):
    for x in log.read_text('utf8').splitlines():
        d = json.loads(x)
        if d['t'] == 'fault' and d['kind'] != 'InjectedFault':
            lines.append('  %s lane %s group %s stage %s seed %s kind %s frame %s' % (
                log.parent.parent.name, d['lane'], d.get('group'), d.get('stage'), d.get('seed'), d['kind'],
                d['frames'][-1] if d.get('frames') else None))
for p in sorted(R.glob('*/admin/projection_*.txt')):
    for x in p.read_text('utf8').splitlines():
        lines.append('  projection recorder %s %s: %s' % (p.parent.parent.name, p.name, x))
lines.append('RESULT: ' + ('PASS' if ok else 'FAIL'))
with out.open('x', encoding='utf8') as f:
    f.write('\n'.join(lines) + '\n')
print('\n'.join(lines))
sys.exit(0 if ok else 1)
