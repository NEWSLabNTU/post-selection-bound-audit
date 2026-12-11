"""CL999G supplement 01: check the strace of selftest_g1.py.  Counts only; prints no path.

Version 02, supersedes selftest_trace_check.py 50f75bad... (kept unchanged; its run on st01.trace is record #6502).
Two changes, both to this checker's own expectations, none to the reader or the test:
  * R04: the test itself reads the access log twice (bytes before and after, to show it is unchanged), so the
    expected count of access-log opens in R04 is exactly 2 (01 expected 0); a reader write would add opens.
  * real-data rule: the directory W/code_r3 itself (opened by the import system and os.walk) is code, like the files
    under it; 01 allowed only 'W/code_r3/...'.  Hits are now counted per category and printed as counts.

Cases are delimited by the opens of TEST_ROOT/markers/<case>.  Per case, successful opens of the synthetic targets
(heldout.h5, heldout_tampered.h5, dev.h5, devmode_target_standin.h5, the access log) are counted and compared with
what each case requires.  Over the whole trace: no open, successful or not, of a path under the dev H5 data root, a
path naming the held-out build root, the a1 package, or anything under W other than W/code_r3.
Parse rules: CL999F classify_hits_01.py parse block (acceptance_checks_02.py lines 83-110), imported from
classify_restage_01.py.
usage: python -I -B selftest_trace_check_02.py TRACE TEST_ROOT CODE_G1
exit: 0 PASS, 1 FAIL.
"""
import sys
from collections import Counter, defaultdict

trace, root, code_g1 = sys.argv[1], sys.argv[2].rstrip('/'), sys.argv[3]
sys.path.insert(0, code_g1)
from classify_restage_01 import parse_trace  # noqa: E402

TARGETS = {'heldout': root + '/heldout.h5', 'tampered': root + '/heldout_tampered.h5', 'dev': root + '/dev.h5',
           'devtarget': root + '/devmode_target_standin.h5', 'log': root + '/log/HO7B_LABEL_ACCESS_LOG.md'}
W = '/home/thsxw/cl999_ho7b_decision/'
FORBIDDEN = ('/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133', 'cl999_heldout_build', 'private_ho7b_a1')

with open(trace, encoding='utf-8', errors='replace') as handle:
    events = parse_trace(handle.read().splitlines())
print('parse_trace events %d' % len(events))

segment = 'setup'
order = defaultdict(list)
counts = defaultdict(Counter)
forbidden = Counter()
for path, _flags, result, _err in events:
    if path.startswith(root + '/markers/'):
        segment = path.rsplit('/', 1)[1]
        continue
    if FORBIDDEN[0] in path:
        forbidden['dev_data_root'] += 1
    elif FORBIDDEN[1] in path:
        forbidden['heldout_build_root'] += 1
    elif FORBIDDEN[2] in path:
        forbidden['a1_package'] += 1
    elif path == W + 'code_r3' or path.startswith(W + 'code_r3/'):
        forbidden['allowed_W_code_r3_dir_itself' if path == W + 'code_r3' else 'allowed_W_code_r3_files'] += 1
    elif path.startswith(W) or path == W.rstrip('/'):
        forbidden['W_other'] += 1
    if result < 0:
        continue
    for name, target in TARGETS.items():
        if path == target:
            counts[segment][name] += 1
            order[segment].append(name)

checks = []


def need(label, ok):
    checks.append(ok)
    print('%-58s %s' % (label, 'PASS' if ok else 'FAIL'))


def first(seg, name):
    seq = order[seg]
    return seq.index(name) if name in seq else None


for seg in ('R01_heldout_positive_and_log', 'R02_heldout_reread_refused', 'R03_heldout_reopen_refused'):
    c = counts[seg]
    log_first, h5_first = first(seg, 'log'), first(seg, 'heldout')
    need('%s: held-out opens %d (>= 2: digest, h5py)' % (seg, c['heldout']), c['heldout'] >= 2)
    need('%s: access log opened before the H5' % seg,
         log_first is not None and h5_first is not None and log_first < h5_first)
for seg in ('R04_approval_digest_one_bit', 'R05_approval_file_differs', 'R06_release_digest_differs',
            'R07_release_manifest_not_a1', 'R08_release_h5_line_twice', 'R10_standin_path_outside_root',
            'R11_unknown_window', 'R12_log_foreign_line'):
    c = counts[seg]
    need('%s: H5 opens %d' % (seg, c['heldout'] + c['tampered']), c['heldout'] + c['tampered'] == 0)
need('R04_approval_digest_one_bit: access log opens %d (exactly 2: the test\'s own before/after reads)'
     % counts['R04_approval_digest_one_bit']['log'], counts['R04_approval_digest_one_bit']['log'] == 2)
for seg in ('R05_approval_file_differs', 'R06_release_digest_differs',
            'R07_release_manifest_not_a1', 'R08_release_h5_line_twice', 'R10_standin_path_outside_root',
            'R11_unknown_window'):
    need('%s: access log opens %d' % (seg, counts[seg]['log']), counts[seg]['log'] == 0)
c = counts['R09_heldout_h5_digest_differs']
need('R09: tampered H5 opens %d (1: digest only, never h5py)' % c['tampered'], c['tampered'] == 1)
need('R09: access log first half written before the digest', first('R09_heldout_h5_digest_differs', 'log') is not None)
outside_setup = sum(counts[s]['devtarget'] for s in counts if s != 'setup')
need('D01 and every later case: stand-in dev target opens %d' % outside_setup, outside_setup == 0)
for seg in ('D01_real_binding_standin_path', 'D02_path_variant_refused', 'D03_no_unlock',
            'D04_unlock_registration_differs'):
    need('%s: dev.h5 opens %d' % (seg, counts[seg]['dev']), counts[seg]['dev'] == 0)
need('D06: dev.h5 opens %d (1: digest only)' % counts['D06_dev_digest_differs']['dev'],
     counts['D06_dev_digest_differs']['dev'] == 1)
need('D05: dev.h5 opens %d (>= 3: cold digest, h5py, warm digest)' % counts['D05_dev_positive_timed_cold']['dev'],
     counts['D05_dev_positive_timed_cold']['dev'] >= 3)
for name in ('dev_data_root', 'heldout_build_root', 'a1_package', 'W_other', 'allowed_W_code_r3_dir_itself',
             'allowed_W_code_r3_files'):
    print('path category %-30s opens %d' % (name, forbidden[name]))
real = sum(forbidden[n] for n in ('dev_data_root', 'heldout_build_root', 'a1_package', 'W_other'))
need('whole trace: opens of real data paths %d' % real, real == 0)
print('TRACE CHECK %d/%d %s' % (sum(checks), len(checks), 'PASS' if all(checks) else 'FAIL'))
sys.exit(0 if all(checks) else 1)
