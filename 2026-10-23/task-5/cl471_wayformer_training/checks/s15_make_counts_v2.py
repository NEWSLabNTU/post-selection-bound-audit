"""CL539: build the count rehearsal candidate v2 (NOT approved, NOT run).

First output (kept):  records/s15_counts_1.txt, 5 of 32 items differed, all five the probe's.
Diagnostic (kept):    records/s15_counts_diag_1.txt, raw values only: in that world the one daemon is v3.1; the probe is v3.2's and puts it
                      under other_daemons, as it is written to.
Cause:                my driver.  It asked one world for two incompatible things: "switch check group 1 READY" needs v3.1 waiting, "probe
                      sees one v3.2 daemon" needs the switched layout.  Both expectations are right, each in its own world.
Why not under CL539 R2: the fix changes the setup of cases (condition 3), and no v3.2 exists on 142 to compare with (condition 6).
Change:               every phase is measured twice: in the waiting v3.1 world (census and switch check, as before) and, for the probe alone,
                      in that same phase after the real migrate, stop and start scripts.
Not changed:          any item, name or expected value (the item() calls are compared as source text below); any package file."""
import ast
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s15_rehearse_counts_v1.py').read_bytes().decode('utf-8')


def once(text, a, b):
    assert text.count(a) == 1, a
    return text.replace(a, b)


a = old.index("    d = watch_v5_1.reading(PROBE)")
b = old.index("    rc, lines = w.send('remote/switch_check")
block = old[a:b]
new = old[:a] + old[b:]
new = once(new, "def measure(phase, job, training):\n",
           "def probe(phase, job, training):\n" + block + "\n\n"
           "def switch():\n"
           "    for rel in ('remote/migrate_v3_2_r2.sh', 'remote/stop_v3_1_r2.sh', 'remote/start_v3_2_r2.sh'):\n"
           "        rc, lines = w.send(rel)\n"
           "        assert rc == 0, (rel, rc, lines[-2:])\n"
           "\n\n"
           "def measure(phase, job, training, switched=False):\n"
           "    if switched:\n"
           "        return probe(phase, job, training)\n")
new = once(new, "def with_job():\n    w.fresh(prods=w.products(15), repack=False)\n",
           "def with_job(switched=False):\n    w.fresh(prods=w.products(15), repack=False)\n    if switched:\n        switch()\n")
head = new[:new.index("w.fresh(prods=w.products(15))\nmeasure('idle'")]
new = head + '''for switched in (False, True):
    def plain():
        w.fresh(prods=w.products(15))
        if switched:
            switch()

    plain()
    measure('idle', False, False, switched)
    keep = transfer()
    measure('transfer', False, False, switched)
    with_job(switched)
    measure('repack', True, False, switched)
    keep = transfer()
    measure('repack and transfer', True, False, switched)
    plain()
    w.put('/tmp/fake_entry/train_entry.py', 'import os, time\\nfor _ in range(8):\\n    if os.fork() == 0:\\n        break\\ntime.sleep(400)\\n')
    keep = subprocess.Popen([w.PY, '-B', '/tmp/fake_entry/train_entry.py'], start_new_session=True)
    time.sleep(1.5)
    measure('training', False, True, switched)
w.end_all()
print('COUNT_REHEARSAL items=%d differences=%d %s' % (count[0], len(bad), bad))
raise SystemExit(1 if bad else 0)
'''


def items(text):
    return sorted(' '.join(ast.get_source_segment(text, n).split()) for n in ast.walk(ast.parse(text))
                  if isinstance(n, ast.Call) and getattr(n.func, 'id', None) == 'item')


same = items(old) == items(new)
with open(H / 'checks/s15_rehearse_counts_v2.py', 'xb') as f:
    f.write(new.encode('utf-8'))
with open(H / 'records/s15_rehearse_counts_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), 'checks/s15_rehearse_counts_v1.py', 'checks/s15_rehearse_counts_v2.py', lineterm='', n=0)) + '\n')
print('CANDIDATE %s checks/s15_rehearse_counts_v2.py (not run) item_calls=%d identical=%s' % (hashlib.sha256(new.encode('utf-8')).hexdigest(), len(items(old)), same))
