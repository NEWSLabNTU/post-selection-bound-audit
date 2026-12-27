from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'first_read_s_donor/rehearsal'
t = (R / 'one_passes43.py').read_text('utf-8')
for a, b in ((' made-up release on that set', ' made-up release on that set'),
             ("""gate and 06 does. For""", """gate and 06 does. Supersedes one_passes43.py (kept): there FAR was 12, and with errors of tens of metres the two fits of the made-up 08 lay 1.5e-9 mm apart in the
threshold of S, where the made-up release allows a tenth of 1e-8 in the label-free pass. Here FAR is 4 and the release has the two tolerances of the real one. For"""),
             ('one_passes43.py set', 'one_passes44.py set'), ('one_passes43.py run', 'one_passes44.py run'), ('one_passes43.py prepare', 'one_passes44.py prepare'),
             ("FAR, PASSES = 12., 20261006", "FAR, PASSES, TOLERANCE = 4., 20261006, [1e-7, 1e-10]"),
             ("maker='one_passes43'", "maker=Path(__file__).stem"),
             ("run='one-passes', rehearsal=", "run='one-passes', science=lambda x: dict(x, tolerance=TOLERANCE), rehearsal=")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
(R / 'one_passes44.py').write_text(t, 'utf-8', newline='\n')
