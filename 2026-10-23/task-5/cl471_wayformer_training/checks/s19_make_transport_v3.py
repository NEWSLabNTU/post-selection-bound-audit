"""CL565: build checks/s19_transport_v3.py from checks/s18_transport_v2.py: start and release r4, plus the pre-switch look.  Expectations of
the kept items unchanged; the new items have the same expectation (exact bytes, no flag needed)."""
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
t = (H / 'checks/s18_transport_v2.py').read_text(encoding='utf-8')
for a, b in [
    ("('remote/start_v3_2_r3.sh', False)", "('remote/start_v3_2_r4.sh', False)"),
    ("('remote/release_hold_r3.sh', False)", "('remote/release_hold_r4.sh', False)"),
    ("('checks/s11_hold_look_142_v1.sh', False)):", "('checks/s11_hold_look_142_v1.sh', False),\n                  ('checks/s19_preswitch_look_142_v1.sh', False)):"),
    ('"""CL555 (v2 of checks/s15_transport_v1.py:', '"""CL565 (v3, built by checks/s19_make_transport_v3.py: start/release r4 and the pre-switch look).  CL555 (v2 of checks/s15_transport_v1.py:'),
]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
compile(t, 'checks/s19_transport_v3.py', 'exec')
with open(H / 'checks/s19_transport_v3.py', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('GENERATED %s checks/s19_transport_v3.py' % hashlib.sha256(t.encode('utf-8')).hexdigest())
