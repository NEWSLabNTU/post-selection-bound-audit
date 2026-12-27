"""Waiter first, its environment checked, release file last; and a short driver with the segment 1 cases only."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'code/superseded/make_seg1x_release_a01.py').read_text(encoding='utf-8')
def r(a, b):
    global t
    assert t.count(a) == 1, (a, t.count(a)); t = t.replace(a, b)
r("""for p, d in (('{work}.json', '{cfg.hex()}'), ('{r}/RELEASE/{name}', '{new.hex()}'), ('{r}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(p, 'xb').write(bytes.fromhex(d))
PY
( cd $R/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
""", """open('{work}.json', 'xb').write(bytes.fromhex('{cfg.hex()}'))
PY
""")
r("""cat {work}/events.jsonl
P=$(""", "P=$(")
r("""|| echo "STOP the allocator setting did not reach the waiter"
""", """|| {{ echo "STOP the allocator setting did not reach the waiter; no release is placed"; exit 3; }}
{site['python']} -I -B - <<'PY'
for p, d in (('{r}/RELEASE/{name}', '{new.hex()}'), ('{r}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(p, 'xb').write(bytes.fromhex(d))
PY
( cd $R/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
sleep {site['poll_seconds'] + 5}
cat {work}/events.jsonl
""")
(D / 'code/make_seg1x_release.py').write_bytes(t.encode())

c = (D / 'scripts/rehearsal_p7g_cases.py').read_text(encoding='utf-8')
full = (D / 'code/p7g_rehearsal/rehearse_p7g.py').read_text(encoding='utf-8')
head = full[:full.index("led = must('a01_ledger_sealed'")]
def part(a, b):
    i = c.index(a); return c[i:c.index(b, i)]
mid = ("import waiter  # noqa: E402\nsys.path.insert(0, str(HAND))\nGPU = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'\n"
       + part("real, _ = landing('p6/s06'", "first = must('h02") + part("card = ROOT / 'card.txt'", "(ROOT / 'FIT_EXIT.json')")
       + part("session = 'wfp7_rehearsal", "(ROOT / 'site.json')") + part("def until(test", "time.sleep(5)"))
seg = c[c.index("# ---- segment 1 under the other allocator"):]
def s(a, b):
    global seg
    assert seg.count(a) == 1, (a, seg.count(a)); seg = seg.replace(a, b)
s("def switch(tag, fit, late_fit=False):", "def switch(tag, fit, launched=False):")
s("    site = dict(root=str(r)", "    if launched:\n        until(lambda: 'launch' in (r / 'waiter_s06/events.jsonl').read_text())\n    site = dict(root=str(r)")
s("r, first, rc, text = switch('seg1b', fit=True) ", "r, first, rc, text = switch('seg1b', fit=True, launched=True) ")
s("check('s06_switch_refuses_after_a_launch', rc in (2, 3)", "check('s06_switch_refuses_after_a_launch', rc == 2")
s("first.wait(300)\n", """check('s07_the_first_waiter_then_finishes_alone', first.wait(300) == 0 and (r / 'sets/s06_reference_xy30/SEAL.json').is_file())
r, first, rc, text = switch('seg1c', fit=True)               # either the first waiter launched before the move, or it never does: one set in both cases
new = (r / 'waiter_s06_x').exists()
until(lambda: (r / ('waiter_s06_x' if new else 'waiter_s06') / 'EXIT.json').is_file())
check('s08_one_waiter_only_whatever_the_moment', ('launch' in kinds(r / 'waiter_s06/events.jsonl')) != new and (rc == 0) == new and (r / 'sets/s06_reference_xy30/SEAL.json').is_file(),
      'rc %d, new waiter %s' % (rc, new))
""")
end = full[full.index("for f in sorted(CODE.rglob('*.py')):"):].replace('CODE.rglob', 'FIRST.rglob').replace('relative_to(CODE)', 'relative_to(FIRST)')
(D / 'code/p7g_rehearsal/rehearse_seg1x.py').write_bytes((head + mid + seg + end).encode())
m = (D / 'code/p7g_rehearsal/make_rehearsal.py').read_text(encoding='utf-8')
m = m.replace('rehearse_p7g', 'rehearse_seg1x').replace('rehearsal_p7g_', 'rehearsal_seg1x_')
(D / 'code/p7g_rehearsal/make_rehearsal_seg1x.py').write_bytes(m.encode())
g = (D / 'scripts/run_rehearsal_p7g.sh').read_text(encoding='utf-8')
g = g.replace('code/p7g_rehearsal/make_rehearsal.py', 'code/p7g_rehearsal/make_rehearsal_seg1x.py').replace('rehearse_p7g', 'rehearse_seg1x').replace('PRE_RUN_SHA_P7G', 'PRE_RUN_SHA_SEG1X').replace('REHEARSAL_P7G', 'REHEARSAL_SEG1X')
(D / 'scripts/run_rehearsal_seg1x.sh').write_bytes(g.encode())
