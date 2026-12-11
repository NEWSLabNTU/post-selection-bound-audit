"""r3, supersedes test_cl807_shard_records_r2.py (run once 2026-12-06; the user approved r3 at about 20:00).
r2's S2_position_differs case passed position twice to record_for, the same harness mechanism as run 1 (wid).
r3 changes a recorded position or window id only through keyword-only as_position / as_wid, refuses unknown
override names, and adds --t5 for the layout on 142. No case is dropped; no expected value changed.
r2 itself superseded test_cl807_shard_records.py (wid passed twice).

Stand-in tests of code/cl807_shard_records.py for plan rows S1, S2 (record side), S3 and S6 (dispatch 46d78c38 s3).

Each property has a case that must pass and single-field violations that must fail for the stated reason.
Runs on synthetic counters in a fresh temporary directory; reads no gate input, writes nothing outside that directory.
usage: python test_cl807_shard_records_r3.py WORK_PARENT [--t5 DIR] [--windows-dir-fsync-stand-in]
  --t5 DIR: tree holding cl807_wayformer_noise_production/code and cl471_wayformer_training/cl787_stage_a
  (default: two levels above this file, i.e. T5 on the PC; on 142 the gate bundle directory).
  WORK_PARENT: an existing directory that receives one temporary directory, removed at the end.
  --windows-dir-fsync-stand-in: replace the directory fsync with a no-op (Windows cannot open a directory for fsync);
  allowed only when os.name == 'nt' and printed in the output. On 142 the flag is not given.
"""
from collections import Counter
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve()
T5 = Path(sys.argv[sys.argv.index('--t5') + 1]).resolve() if '--t5' in sys.argv else HERE.parents[2]
sys.path.insert(0, str(T5 / 'cl807_wayformer_noise_production/code'))
sys.path.insert(0, str(T5 / 'cl471_wayformer_training/cl787_stage_a'))

import cl807_shard_records as R  # noqa: E402
from wfledger.storage import canonical, digest  # noqa: E402

RESULTS = []


def report(name, ok, detail=''):
    RESULTS.append(ok)
    print('CASE', name, 'OK' if ok else 'UNEXPECTED', detail, flush=True)


def must_pass(name, fn):
    try:
        value = fn()
    except Exception as error:  # noqa: BLE001
        report(name, False, f'raised {type(error).__name__}: {error}')
        return None
    report(name, True, 'passed')
    return value


def must_fail(name, fn, kind, fragment):
    try:
        fn()
    except kind as error:
        ok = fragment in str(error)
        report(name, ok, f'refused: {type(error).__name__}: {str(error)[:120]}' if ok
               else f'refused for another reason: {error}')
        return
    except Exception as error:  # noqa: BLE001
        report(name, False, f'wrong exception {type(error).__name__}: {error}')
        return
    report(name, False, 'accepted')


IDENTITY = dict(binding_sha256='a' * 64, wave_sha256='b' * 64, rate_sha256='c' * 64, gates_dispatch_sha256='d' * 64)
STEPS = ['w_alpha', 'w_bravo', 'w_charlie', 'w_delta', 'w_echo']
# cache ordinals deliberately differ from the positions, so an ordinal taken from a position is visible
ORDINALS = {'w_alpha': 1207, 'w_bravo': 33, 'w_charlie': 2900, 'w_delta': 5, 'w_echo': 718}


def evidence(position):
    # zero-valued keys on purpose: the single-process loop keeps them via Counter.update
    zero = Counter({'S0_identical': 3 + position, 'S0_mismatch': 0})
    positive = Counter({'moved': 10 * position, 'unmoved': 0, f'only_{position % 2}': 1})
    markers = Counter({'tag_ok': 2, 'tag_missing': 0})
    return zero, positive, markers, 4, 1


def single_process_reference():
    zero, positive, markers = Counter(), Counter(), Counter()
    groups = pseudo = windows = 0
    for position, _ in enumerate(STEPS):
        z, p, m, g, s = evidence(position)
        zero.update(z); positive.update(p); markers.update(m)
        groups += g; pseudo += s; windows += 1
    return zero, positive, markers, groups, pseudo, windows


OVERRIDES = {'identity', 'scope', 'ordinal', 'zero', 'positive', 'markers', 'groups', 'pseudo'}


def record_for(position, wid, *, as_position=None, as_wid=None, **override):
    unknown = set(override) - OVERRIDES
    if unknown:
        raise TypeError(f'record_for: unknown override {sorted(unknown)}')
    z, p, m, g, s = evidence(position)
    fields = dict(identity=IDENTITY, scope='rehearsal', position=position if as_position is None else as_position,
                  wid=wid if as_wid is None else as_wid, ordinal=ORDINALS.get(wid, 0),
                  zero=z, positive=p, markers=m, groups=g, pseudo=s)
    fields.update(override)
    return R.make_record(fields['identity'], fields['scope'], fields['position'], fields['wid'], fields['ordinal'],
                         fields['zero'], fields['positive'], fields['markers'], fields['groups'], fields['pseudo'])


def commit_by_shards(directory, shards):
    for shard in range(shards):
        for position, wid in R.assigned(STEPS, shard, shards):
            R.commit_record(directory, record_for(position, wid))


def fresh(base, name):
    path = Path(base) / name
    path.mkdir()
    return path


def rewrite(path, record_or_bytes):
    data = record_or_bytes if isinstance(record_or_bytes, bytes) else canonical(record_or_bytes) + b'\n'
    os.chmod(path, 0o644)
    path.write_bytes(data)


def merge_with_add(directory, scope, steps, ordinals):
    """The rejected alternative for S3: Counter.__add__ drops counts that are not positive."""
    zero = Counter()
    for position, wid in enumerate(steps):
        record = R.load_record(Path(directory) / R.record_name(scope, wid), IDENTITY, scope, wid, position,
                               ordinals[wid])
        zero = zero + Counter(record['zero'])
    return zero


def main():
    parent = Path(sys.argv[1])
    if '--windows-dir-fsync-stand-in' in sys.argv:
        if os.name != 'nt':
            raise SystemExit('the fsync stand-in is for Windows only')
        R._sync_dir = lambda directory: None
        print('NOTE directory fsync replaced by a no-op (Windows stand-in); 142 runs without it', flush=True)
    base = Path(tempfile.mkdtemp(prefix='cl807_shard_test_', dir=parent))
    print('WORK', base, flush=True)
    try:
        run(base)
    finally:
        shutil.rmtree(base)
    bad = RESULTS.count(False)
    print('TOTAL', len(RESULTS), 'UNEXPECTED', bad)
    print('RESULT', 'PASS' if bad == 0 and RESULTS else 'FAIL')
    sys.exit(0 if bad == 0 and RESULTS else 1)


def run(base):
    ref_zero, ref_positive, ref_markers, ref_groups, ref_pseudo, ref_windows = single_process_reference()

    # A: shard assignment is a partition of the registered positions
    def partition():
        for n in (0, 1, 2, 5, 7, 2915):
            steps = [f'w{i}' for i in range(n)]
            for shards in range(1, 10):
                seen = [p for k in range(shards) for p, _ in R.assigned(steps, k, shards)]
                if sorted(seen) != list(range(n)) or len(seen) != len(set(seen)):
                    raise AssertionError(f'not a partition: n={n} shards={shards}')
    must_pass('A_partition_all_counts', partition)
    must_fail('A_shard_equals_count', lambda: R.assigned(STEPS, 2, 2), ValueError, 'invalid shard')
    must_fail('A_negative_shard', lambda: R.assigned(STEPS, -1, 2), ValueError, 'invalid shard')

    # S1 coverage and S3 zero keys, pass case: two shards, then merge equals the single-process loop
    d = fresh(base, 's1_pass')
    commit_by_shards(d, 2)
    must_pass('S1_complete_directory', lambda: R.check_directory(d, {'rehearsal': STEPS}))
    merged = must_pass('S1_S3_merge_two_shards', lambda: R.merge_scope(d, IDENTITY, 'rehearsal', STEPS, ORDINALS))
    if merged is not None:
        zero, positive, markers, groups, pseudo, windows = merged
        same = (dict(zero), dict(positive), dict(markers), groups, pseudo, windows) == \
               (dict(ref_zero), dict(ref_positive), dict(ref_markers), ref_groups, ref_pseudo, ref_windows)
        report('S3_merge_equals_single_loop', same, f'zero={dict(zero)}')
        report('S3_zero_keys_kept', zero.get('S0_mismatch') == 0 and 'unmoved' in positive and 'tag_missing' in markers,
               'S0_mismatch, unmoved, tag_missing present with 0')
        report('S3_receipt_bytes_equal', canonical(dict(zero)) == canonical(dict(ref_zero))
               and canonical(dict(positive)) == canonical(dict(ref_positive)), 'canonical bytes')
    d3 = fresh(base, 's1_three_shards')
    commit_by_shards(d3, 3)
    m3 = must_pass('S1_merge_three_shards', lambda: R.merge_scope(d3, IDENTITY, 'rehearsal', STEPS, ORDINALS))
    if m3 is not None and merged is not None:
        report('S1_shard_count_invariant', [dict(x) if isinstance(x, Counter) else x for x in m3]
               == [dict(x) if isinstance(x, Counter) else x for x in merged], '2 vs 3 shards')

    # S3 must fail: the same records merged with '+' lose the zero-valued key
    added = merge_with_add(d, 'rehearsal', STEPS, ORDINALS)
    report('S3_plus_merge_differs_from_reference', dict(added) != dict(ref_zero) and 'S0_mismatch' not in added,
           f'plus-merge zero={dict(added)} (caught: differs from the single-process evidence)')

    # S1 must fail: one record deleted
    d = fresh(base, 's1_deleted')
    commit_by_shards(d, 2)
    os.unlink(d / R.record_name('rehearsal', 'w_delta'))
    must_fail('S1_one_record_deleted', lambda: R.check_directory(d, {'rehearsal': STEPS}), ValueError,
              'missing per-window records')
    # S4 shape: one window left out of one shard (shard 1 skips its first window)
    d = fresh(base, 's4_left_out')
    for shard in range(2):
        rows = R.assigned(STEPS, shard, 2)
        for position, wid in (rows[1:] if shard == 1 else rows):
            R.commit_record(d, record_for(position, wid))
    must_fail('S4_window_left_out_of_shard', lambda: R.check_directory(d, {'rehearsal': STEPS}), ValueError,
              'missing per-window records')
    # S1 must fail: one record duplicated under another name, and an unregistered window
    d = fresh(base, 's1_duplicated')
    commit_by_shards(d, 2)
    shutil.copyfile(d / R.record_name('rehearsal', 'w_bravo'), d / 'rehearsal_w_bravo.json.copy')
    must_fail('S1_one_record_duplicated', lambda: R.check_directory(d, {'rehearsal': STEPS}), ValueError,
              'extra or repeated per-window records')
    d = fresh(base, 's1_unregistered')
    commit_by_shards(d, 2)
    R.commit_record(d, record_for(5, 'w_foxtrot', ordinal=1))
    must_fail('S1_unregistered_window', lambda: R.check_directory(d, {'rehearsal': STEPS}), ValueError,
              'extra or repeated per-window records')
    must_fail('S1_registered_window_repeated', lambda: R.check_directory(d, {'rehearsal': STEPS + ['w_bravo']}),
              ValueError, 'registered window repeats')
    d = fresh(base, 's1_double_commit')
    R.commit_record(d, record_for(1, 'w_bravo'))
    must_fail('S1_same_window_committed_twice', lambda: R.commit_record(d, record_for(1, 'w_bravo')),
              FileExistsError, '')

    # S2 record side: the cache ordinal and position recorded must equal the registered ones
    d = fresh(base, 's2')
    good = R.commit_record(d, record_for(2, 'w_charlie'))
    must_pass('S2_cache_ordinal_record_loads', lambda: R.load_record(good, IDENTITY, 'rehearsal', 'w_charlie', 2,
                                                                     ORDINALS['w_charlie']))
    # shard 0 of 2 holds positions 0, 2, 4; w_charlie is its second window: in-shard position 1
    bad = d / 'bad_ordinal'
    bad.mkdir()
    path = R.commit_record(bad, record_for(2, 'w_charlie', ordinal=1))
    must_fail('S2_ordinal_from_shard_position', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_charlie', 2,
                                                                      ORDINALS['w_charlie']),
              ValueError, 'cache ordinal differs')
    badp = d / 'bad_position'
    badp.mkdir()
    path = R.commit_record(badp, record_for(2, 'w_charlie', as_position=1))
    must_fail('S2_position_differs', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_charlie', 2,
                                                           ORDINALS['w_charlie']), ValueError, 'position')
    badi = d / 'bad_identity'
    badi.mkdir()
    path = R.commit_record(badi, record_for(2, 'w_charlie', identity=dict(IDENTITY, wave_sha256='e' * 64)))
    must_fail('S2_identity_differs', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_charlie', 2,
                                                           ORDINALS['w_charlie']), ValueError, 'identity')

    # record integrity: tampered counter, non-canonical bytes, non-integer counter
    d = fresh(base, 'integrity')
    path = R.commit_record(d, record_for(3, 'w_delta'))
    record = json.loads(path.read_bytes())
    tampered = dict(record, zero=dict(record['zero'], S0_mismatch=1))
    rewrite(path, tampered)
    must_fail('INT_counter_changed_digest_kept', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_delta', 3,
                                                                       ORDINALS['w_delta']), ValueError, 'digest differs')
    rewrite(path, (json.dumps(record, sort_keys=True, indent=1) + '\n').encode())
    must_fail('INT_non_canonical_bytes', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_delta', 3,
                                                               ORDINALS['w_delta']), ValueError, 'not canonical')
    body = {k: v for k, v in record.items() if k != 'body_sha256'}
    body['positive'] = dict(body['positive'], unmoved=False)
    rewrite(path, dict(body, body_sha256=digest(canonical(body))))
    must_fail('INT_boolean_counter', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_delta', 3,
                                                           ORDINALS['w_delta']), ValueError, 'not integer maps')

    # S6 resume: committed records stay, the in-flight window's temporary file is cleared and redone
    d = fresh(base, 's6_resume')
    for position, wid in R.assigned(STEPS, 0, 2)[:2]:
        R.commit_record(d, record_for(position, wid))
    before = {p.name: p.read_bytes() for p in d.iterdir()}
    stale = d / f'.{R.record_name("rehearsal", "w_echo")}.424242.tmp'
    stale.write_bytes(canonical(record_for(4, 'w_echo'))[:40])
    must_fail('S6_leftover_temporary_refused_by_merge',
              lambda: R.check_directory(d, {'rehearsal': ['w_alpha', 'w_charlie', 'w_echo']}), ValueError,
              'unfinished temporary records remain')
    resumed, computed = 0, 0
    for position, wid in R.assigned(STEPS, 0, 2):
        R.clear_stale(d, 'rehearsal', wid)
        target = d / R.record_name('rehearsal', wid)
        if target.exists():
            R.load_record(target, IDENTITY, 'rehearsal', wid, position, ORDINALS[wid])
            resumed += 1
            continue
        R.commit_record(d, record_for(position, wid))
        computed += 1
    kept = all((d / name).read_bytes() == data for name, data in before.items())
    report('S6_resume_skips_committed_redoes_in_flight', (resumed, computed, kept, stale.exists()) == (2, 1, True, False),
           f'resumed={resumed} computed={computed} committed_bytes_kept={kept} stale_left={stale.exists()}')
    # S6 must fail: a truncated last record is not accepted as committed
    d = fresh(base, 's6_truncated')
    path = R.commit_record(d, record_for(4, 'w_echo'))
    full = path.read_bytes()
    rewrite(path, full[:-1])
    must_fail('S6_truncated_no_newline', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_echo', 4,
                                                               ORDINALS['w_echo']), ValueError, 'not a complete commit')
    rewrite(path, full[:len(full) // 2] + b'\n')
    must_fail('S6_truncated_half', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_echo', 4, ORDINALS['w_echo']),
              ValueError, 'not complete JSON')
    rewrite(path, full)
    must_pass('S6_full_record_loads', lambda: R.load_record(path, IDENTITY, 'rehearsal', 'w_echo', 4,
                                                            ORDINALS['w_echo']))


if __name__ == '__main__':
    main()
