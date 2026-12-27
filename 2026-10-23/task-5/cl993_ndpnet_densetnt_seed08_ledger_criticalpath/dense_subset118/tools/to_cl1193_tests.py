"""Tests for the changes of to_cl1193.py; the card trial's second window becomes one that entry r4 refused (a4a6b297b2657406, arms N1b_0.1 and N2_0.1)."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def edit(f, pairs):
    p = H / f; t = p.read_text(encoding='utf-8')
    for x, y in pairs: assert t.count(x) == 1, (f, t.count(x), x[:80]); t = t.replace(x, y)
    p.write_bytes(t.encode()); print('ok', f)
(H / 'shards/two.txt').write_bytes(b'8d3dcbce25f90722\na4a6b297b2657406\n')
edit('code/run_shard.py', [("return 101 if type(s).__name__ == 'OutOfMemoryError' else 1", "return 101 if type(s).__name__ == 'OutOfMemoryError' or 'out of memory' in str(s) else 1")])
edit('tools/test_subset_job.py', [
 ("ram=90000000, done=(), spoil=False):", "ram=90000000, done=(), spoil=False, free0=24000):"),
 ("(('apps', apps), ", "(('apps', apps), ('free_' + G0, f'{free0}\\n'), ('free_' + G1, '24000\\n'), "),
 ("exit 9; cat {P(C)}/apps\\n')", "exit 9; case \"$*\" in *memory.free*) cat {P(C)}/free_$2 ;; *) cat {P(C)}/apps ;; esac\\n')"),
 ("    C = make('busy', apps=f'{G0}, 99999999\\n', done=ALL[:285]); rc, o = go(C, during=until(lambda c: len(done(c)) == 288)); case('18_someone_on_card_0', {G1}, {gpu(x) for x in ent(C)})\n",
  "    C = make('full', free0=3999, done=ALL[:285]); rc, o = go(C, during=until(lambda c: 'LANE_END gpu1 rc=0' in now(c))); case('18_card_0_has_one_MiB_too_little', ({G1}, 288, True), ({gpu(x) for x in ent(C)}, len(done(C)), o.index('LANE_END gpu1 rc=0') < o.index('LANE_END gpu0 rc=9')))\n"
  "    C = make('shared', apps=f'{G0}, 99999999\\n', free0=4000, done=ALL[:285]); rc, o = go(C); case('18b_someone_on_card_0_and_room_enough', ({G0, G1}, GOOD, True), ({gpu(x) for x in ent(C)}, end(o), 'others [99999999 ]' in o))\n"),
 ("    for code in (3, 6, 8): C = make(", "    C = make('oom', done=(*CARDS, *ALL[:284]), bad='run_shard.py*20261008_t93*_a[123].json*) exit 101 ;;'); rc, o = go(C); case('23b_no_card_memory_is_waited_out', (GOOD, 4), (end(o), sum(tag(x) == '20261008_t93' for x in ent(C))))\n    C = make('oom_always', done=(*CARDS, *ALL[:274]), bad='run_shard.py*20261008_t84*) exit 101 ;;'); rc, o = go(C); case('23c_the_eleventh_time_stops', (11, False), (sum(tag(x) == '20261008_t84' for x in ent(C)), '20261008_t84' in done(C)))\n    for code in (3, 6, 8): C = make(")])
t = (H / 'tools/test_shard_118.py').read_text(encoding='utf-8'); a = t.index('def stored(tag, exc, at=1):'); b = t.index("J = W / 'job'; (J / 'done').mkdir")
new = '''def stored(tag, exc, at=1, upto=10 ** 9, full=0):
    """run_shard.main in a process of its own, as in the job. Calls at+1 to upto of nas_store.store raise exc; full: / has no room until so many pauses are over. Returns exit code, files stored, {arm: digest of the local copy}, HOLDING seen."""
    p = os.fork()
    if p == 0:
        n, k, line, rc, b = [0], [0], run_shard.LINE, 99, io.StringIO(); pause = time.sleep
        def st(con, final, **q):
            n[0] += 1
            if at < n[0] <= upto: raise exc
            return real(con, final, **q)
        def sleep(s):
            k[0] += 1; pause(0.05)
            if k[0] >= full: run_shard.LINE = line
        nas_store.store = st
        if full: run_shard.LINE = 10 ** 18; time.sleep = sleep
        try:
            with contextlib.redirect_stdout(b): rc = run_shard.main(spec(tag))
        except BaseException: import traceback; b.write(traceback.format_exc())
        finally: (W / f'{tag}.log').write_text(b.getvalue()); os._exit(rc)
    rc = os.waitstatus_to_exitcode(os.waitpid(p, 0)[1]); r = json.loads((W / f'rec/{tag}.json').read_text()); left = {a: nas_store.digest(sqlite3.connect(q))[0] for a, q in r['rescued'].items()}; return rc, len(r['stored']), left, (W / tag / 'HOLDING').exists()
last3 = {a: want[a][0] for a in list(want)[1:]}; every = {a: v[0] for a, v in want.items()}
g = stored('unequal', nas_store.Unequal('x')); case('12_read_back_unequal_keeps_the_memory_on_the_disk', g == (6, 1, last3, False), (g[0], g[1], sorted(g[2]), g[3])); g = stored('late', TimeoutError('x'), 0); case('13_no_drive_in_time', g == (8, 0, every, False), (g[0], g[1], sorted(g[2]), g[3]))
g = stored('full', nas_store.Unequal('x'), full=3); case('14_no_room_on_the_disk_stays_in_memory_until_there_is', g == (6, 1, last3, True), (g[0], g[1], sorted(g[2]), g[3])); g = stored('back', TimeoutError('x'), 0, 3, full=10 ** 9); case('14b_no_room_and_the_drive_comes_back', g == (0, 4, {}, True) and len(list(D.glob('back_*.sqlite'))) == 4, g)
'''
(H / 'tools/test_shard_118.py').write_bytes((t[:a] + new + t[b:]).encode()); print('ok tools/test_shard_118.py')
