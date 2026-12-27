from common_t import *
O = out_dir('t4')
L78 = drop_seeds('20261007', '20261008')
if sys.argv[1:] == ['audit']:
    opened = set()
    sys.addaudithook(lambda e, a: opened.add(str(a[0])) if e == 'open' else None)
    r = cut(O, 'review_03', 'audit', ('EXIT_20261008', 'CHECK_20261008', 'HANDED_20261008', 'START_joint', 'EXIT_joint', 'JOINT', 'joint_'))
    opened.clear()
    look(r, {argv(r, '20261008_01')}, True, show=False)
    a = sorted(x for x in opened)
    print('look41 opened', len(a), 'files; not directly in admin/ or orders/ of the run:', [x[-60:] for x in a if Path(x).parent.name not in ('admin', 'orders')])
    r = cut(O, 'C_again_03', 'audit2', L78 + ('EXIT_20261006', 'HANDED_20261006', 'CHECK_20261006', 'ORDER_'))
    import answer41
    opened.clear()
    was = {p: p.stat().st_mtime_ns for p in (r / 'admin').iterdir()}
    answer41.main(r, 'HOLD_20261006_01.json', 'stage', 'session')
    print('answer41 opened, beside admin/ and orders/:', sorted({x[-70:] for x in opened if Path(x).parent.name not in ('admin', 'orders')}))
    print('admin unchanged:', was == {p: p.stat().st_mtime_ns for p in (r / 'admin').iterdir()})
    sys.exit()
print('P 4 GB free, F_product not sealed, reported already: how long does the look stay when it is asked for 540 s')
r = cut(O, 'plain_03', 'P', L78 + ('EXIT_20261006', 'HANDED_', 'CHECK_', 'STATE_'))
q = r / 'admin/STORE_20261006.jsonl'
q.write_bytes(q.read_bytes().split(b'\n')[0] + b'\n')
one = {argv(r, '20261006_01')}
look41.processes = lambda: one
disk = look41.shutil.disk_usage
look41.shutil.disk_usage = lambda p: disk(p)._replace(free=4e9)
for k in range(3):
    t = time.time()
    rc = look41.main(r, 540, 'all')
    print('   look', k + 1, 'exit', rc, 'back after %.2f s' % (time.time() - t))
look41.shutil.disk_usage = disk
print('Q words of the owner that forbid the word')
r = cut(O, 'lasting_03', 'Q', L78 + ('EXIT_20261006', 'HANDED_', 'ORDER_'))
for k, (t, w) in enumerate((('2026-12-24 03:10\n20261006 不要 accept，等我起来', 'accept'), ('2026-12-24 03:12\n20261006 再 check 一次，先别 end', 'end'))):
    p = O / ('no%d.txt' % k)
    p.write_text(t, 'utf-8')
    print('   words:', t.split('\n')[1])
    answer(r, 'HOLD_20261006_0%d.json' % (k + 1), w, 'owner', p)
print('R the root is not made yet (the parent still checks the release)')
print('   exit', subprocess.run([PY, '-B', '-s', str(HERE / 'w/look41.py'), str(O / 'no_root_yet'), '540'], capture_output=True, text=True).returncode)
