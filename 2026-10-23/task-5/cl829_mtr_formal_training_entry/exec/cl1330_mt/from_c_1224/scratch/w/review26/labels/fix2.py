from pathlib import Path
p = Path(__file__).with_name('common_odd.py')
t = p.read_text('utf-8')
a = "valid_21_50=v[21:51].astype(bool))"
assert t.count(a) == 1
p.write_text(t.replace(a, "valid_21_50=np.ones(30, bool))      # native_provider.py:44 asks all thirty of an excluded scene too"), 'utf-8')
q = Path(__file__).with_name('full_read.py')
t = q.read_text('utf-8')
for a, b in (("OUT / 'made.tfrecord'", "OUT / 'try2/made.tfrecord'"), ("OUT / 'proto/causal", "OUT / 'try2/proto/causal"), ("str(OUT / 'proto')", "str(OUT / 'try2/proto')"), ("OUT / 'RELEASE.json'", "OUT / 'try2/RELEASE.json'")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
q.write_text(t, 'utf-8')
