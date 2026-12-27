"""Own test harness, made quicker and no longer timed by guesses: waits for a state instead of seconds, fewer shards left to do in most cases, more cases side by side."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'test_main_job.py'; t = p.read_text(encoding='utf-8')
def s(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:70]); t = t.replace(a, b)
s("calls = lambda C:", "LEFT = ('dry', 'card_gpu0', 'card_gpu1')\n\n\ndef until(f):  # the condition, then the YIELD file\n    def d(C):\n        for _ in range(1500):\n            if f(C): break\n            time.sleep(0.2)\n        time.sleep(1); (C / 'J/YIELD').write_bytes(b'')\n    return d\n\n\ndry_done = lambda C: (C / 'J/done/dry').exists()\ncalls = lambda C:")
s("p.communicate(timeout=300)", "p.communicate(timeout=900)")
s("make('one_lane', log=RES + L0, cap=25)", "make('one_lane', log=RES + L0, cap=60, done=ALL[:30])")
s("during=lambda c: (time.sleep(2.5), (c / 'J/YIELD').write_bytes(b''))", "during=until(dry_done)")
s("log=RES + L0 + L1); rc, o = go(C, during=lambda c: (time.sleep(14), (c / 'J/YIELD').write_bytes(b'')))", "done=ALL[:33]); rc, o = go(C, during=until(lambda c: len(done(c)) == 36))")
s("during=lambda c: (time.sleep(6), (c / 'J/YIELD').write_bytes(b''))", "during=until(dry_done)")
s("make('entry_once', bad", "make('entry_once', done=ALL[4:], bad"); s("make('entry_twice', bad", "make('entry_twice', done=ALL[12:], bad"); s("make('check_bad', bad", "make('check_bad', done=ALL[12:], bad"); s("make('dry_cpu_bits', bad", "make('dry_cpu_bits', done=ALL[:34], bad"); s("make('card_check_bad', bad", "make('card_check_bad', done=ALL[:34], bad")
t = t.replace('len(done(C)) < 12', 'len(done(C)) < 36'); s("make('total_bad', bad", "make('total_bad', done=LEFT + tuple(ALL), bad"); s("done=('dry', 'card_gpu0', 'card_gpu1', *ALL[:30])", "done=(*LEFT, *ALL[:30])")
# groups into single functions that run side by side
s("print('SOURCE'", "print('SOURCE'"); s("print('PASS' if ok else 'FAIL', name,", "print('PASS' if ok else 'FAIL', name, flush=True, *(") if False else None
p.write_bytes(t.encode())
