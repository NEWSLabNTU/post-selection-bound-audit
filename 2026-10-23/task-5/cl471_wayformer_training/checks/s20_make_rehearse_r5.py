"""CL580 section 2: re-point the r4 rehearsals at release r5 by asserted replacements.  Expectations unchanged (r5 refuses or passes for the
same reasons as r4 in every existing case; its extra reads happen only after the existing ones pass).  The pre-switch cases use judge v2.
  checks/s20_rehearse_package_v5.py      from checks/s19_rehearse_package_v4.py
  checks/s20_rehearse_release_cycle_v2.py from checks/s19_rehearse_release_cycle_v1.py
  checks/s20_rehearse_chain_v6.py        from checks/s19_rehearse_chain_v5.py"""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent


def build(src, dst, pairs, diffname):
    text = (H / src).read_text(encoding='utf-8')
    before = text
    for a, b in pairs:
        assert text.count(a) == 1, (dst, a[:90], text.count(a))
        text = text.replace(a, b)
    assert '\r' not in text and 'release_hold_r4.sh' not in text
    compile(text, dst, 'exec')
    with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    d = difflib.unified_diff(before.splitlines(), text.splitlines(), src, dst, lineterm='', n=0)
    with open(H / ('records/%s' % diffname), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(d) + '\n')
    print('GENERATED %s %s' % (hashlib.sha256(text.encode('utf-8')).hexdigest(), dst))


build('checks/s19_rehearse_package_v4.py', 'checks/s20_rehearse_package_v5.py', [
    ('"""CL565 package r4 (built by checks/s19_make_rehearse_package_v4.py', '"""CL580: release r5 and judge v2 (package v5, built by checks/s20_make_rehearse_r5.py from v4).  CL565 package r4 (built by checks/s19_make_rehearse_package_v4.py'),
    ("CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r4.sh'\n", "CHECK, REL = 'remote/switch_check_v3_2_r2.sh', 'remote/release_hold_r5.sh'\n"),
    ("'/pkg/checks/s19_preswitch_judge_v1.py'", "'/pkg/checks/s20_preswitch_judge_v2.py'"),
], 's20_rehearse_package_v4_v5.diff')
build('checks/s19_rehearse_release_cycle_v1.py', 'checks/s20_rehearse_release_cycle_v2.py', [
    ('"""CL565 A: release r4 against a daemon', '"""CL580: release r5 (cycle v2, built by checks/s20_make_rehearse_r5.py from v1).  CL565 A: release r4 against a daemon'),
    ("REL = 'remote/release_hold_r4.sh'\n", "REL = 'remote/release_hold_r5.sh'\n"),
], 's20_rehearse_release_cycle_v1_v2.diff')
build('checks/s19_rehearse_chain_v5.py', 'checks/s20_rehearse_chain_v6.py', [
    ('"""CL565 r4 with watcher v5.4', '"""CL580: release r5 (chain v6, built by checks/s20_make_rehearse_r5.py from v5).  CL565 r4 with watcher v5.4'),
    ("step('remote/release_hold_r4.sh', 0, 'RELEASED')", "step('remote/release_hold_r5.sh', 0, 'RELEASED')"),
], 's20_rehearse_chain_v5_v6.diff')
