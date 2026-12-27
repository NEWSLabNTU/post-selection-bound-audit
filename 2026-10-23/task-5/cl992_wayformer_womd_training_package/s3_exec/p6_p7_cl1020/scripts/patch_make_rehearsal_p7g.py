from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'code/p7f_rehearsal/make_rehearsal.py').read_text(encoding='utf-8')
def r(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a))
    t = t.replace(a, b)
for a in ('rehearse_p7f', 'rehearsal_p7f'):
    t = t.replace(a, a[:-1] + 'g')
r("part in ('p7f',)", "part in ('p7', 'p7f', 'p7g', 'handover')")
r("import hashlib, io, sys, tarfile\n", "import hashlib, io, sys, tarfile\nsys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))\nimport make_handover_package as K\n")
r("    for name, f in members.items():\n        i = tarfile.TarInfo(name); d = f.read_bytes(); i.size = len(d); t.addfile(i, io.BytesIO(d))",
  "    data = {n: f.read_bytes() for n, f in members.items()}\n    data.update({'handover/make_seg1x_release.py': (H / 'code/make_seg1x_release.py').read_bytes(), 'p7g/CODE_MANIFEST.sha256': K.manifest()[1], 'handover/CONFIG_SEED_06.json': K.config()})\n    for name, d in data.items():\n        i = tarfile.TarInfo(name); i.size = len(d); t.addfile(i, io.BytesIO(d))")
r("$R/run $R/code/p7f ", "$R/run $R/code/p7g ")
r("$R/code/configs > $R/console.txt", "$R/code/configs $R/code/p7f $R/code/handover > $R/console.txt")
r('code/p7f_rehearsal/rehearse_p7g.py', 'code/p7g_rehearsal/rehearse_p7g.py')
(D / 'code/p7g_rehearsal/make_rehearsal.py').write_bytes(t.encode())
g = (D / 'scripts/run_rehearsal_p7f.sh').read_text(encoding='utf-8').replace('p7f', 'p7g').replace('P7F', 'P7G')
g = g.replace('find code/p7g code/p7g_rehearsal', 'find code/p7f code/p7g code/handover code/p7g_rehearsal code/make_handover_package.py')
(D / 'scripts/run_rehearsal_p7g.sh').write_bytes(g.encode())
