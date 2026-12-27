from pathlib import Path
p = Path(__file__).with_name('code') / 'labels41.py'
t = p.read_text('utf-8')
for a, b in (
        ("        scene = Scene(BytesIO(self.files.get(x['path'], x['sha256']))).load()       # the bytes that were hashed",
         "        for pause in (5, 30, None):                      # a passing error gave out nothing of this file; another digest is final\n            try:\n                data = self.files.get(x['path'], x['sha256'])\n                break\n            except Refused as e:\n                if str(e) != 'file_unreadable' or pause is None:\n                    raise\n                time.sleep(pause)\n        scene = Scene(BytesIO(data)).load()              # the bytes that were hashed"),
        ("import sys\nfrom contextlib", "import sys\nimport time\nfrom contextlib")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
q = Path(__file__).with_name('code') / 'seed41.py'
t = q.read_text('utf-8')
for a, b in (("            self.unannotated = self.annotated.count(False)\n", "            self.unannotated = self.annotated.count(False)\n            self.unresolved = sum(a['unresolved'] for a in found.values())\n"),
             ("unannotated=self.truth.unannotated,", "unannotated=self.truth.unannotated, unresolved=self.truth.unresolved,")):
    assert t.count(a) == 1, a[:60]
    t = t.replace(a, b)
q.write_text(t, 'utf-8', newline='\n')
