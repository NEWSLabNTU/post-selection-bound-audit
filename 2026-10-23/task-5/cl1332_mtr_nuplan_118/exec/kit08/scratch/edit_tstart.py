from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'test_start_s08.py'
s = p.read_text(encoding='utf-8')
for a, b in ((" *diag_full*) O=", " *diag_full*) [ -f $R/killed ] && exit 137; O="),
             ("s#bash run.sh#bash $R/shim.sh run.sh#\"", "s#bash run.sh#bash $R/shim.sh run.sh#; s#/proc/meminfo#$R/meminfo#g\""),
             ("    (P / 'chain_r3/tools/readback_ledger.py').write_bytes(b'toy\\n')\n", "    (P / 'chain_r3/tools/readback_ledger.py').write_bytes(b'toy\\n')\n    (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\\n' % (99 * 1048576))\n"),
             ("with ThreadPoolExecutor(2) as ex:\n    for f in [ex.submit(go, n) for n in (sys.argv[5:] or ['good', 'k4_no'])]:\n", '''def killed(name):
    """Production part alone; the first part of the cause run is killed.  Host memory is one GiB short at first."""
    R = site(name)
    (R / 'killed').write_text('x')
    (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\\n' % (79 * 1048576))
    seed_files = [l.split('  ')[1].rstrip("' | sha256sum -c --quiet") for l in []]
    rc, o, _ = run(R, 'START_CHECKS_S08.sh')
    wait(R / 'prod_r1/log/checks_gpu0_s08_w2/chain.log', 'K4_JUDGE_EXIT')
    rc, o, _ = run(R, 'START_PROD_S08.sh')
    u = wait(R / 'prod_r1/cause_full_s08/RUN.log', 'waits for host memory')
    time.sleep(3)
    n = lambda: sum('diag_full' in x for x in (R / 'calls').read_text(encoding='utf-8').splitlines())
    early = n()
    (R / 'meminfo').write_bytes(b'MemAvailable: %d kB\\n' % (81 * 1048576))
    t = wait(R / 'prod_r1/log/prod_s08_gpu1/after.log', 'AFTER_END')
    u = (R / 'prod_r1/cause_full_s08/RUN.log').read_text(encoding='utf-8')
    check(name + ': must fail: one GiB of host memory short waits; a killed part is not run again', early == 0 and n() == 1 and 'killed (137), not run again' in u and 'CAUSE_EXIT 1' in t, t + u)


with ThreadPoolExecutor(3) as ex:
    for f in [ex.submit(killed if n == 'killed' else go, n) for n in (sys.argv[5:] or ['good', 'k4_no', 'killed'])]:
'''.replace('''    seed_files = [l.split('  ')[1].rstrip("' | sha256sum -c --quiet") for l in []]\n''', ''))):
    assert s.count(a) == 1, (s.count(a), a)
    s = s.replace(a, b)
p.write_bytes(s.encode())
