"""copy_retry: a scene file that the system cannot open or read is asked for again, up to 20 times; nothing of it was delivered yet, so no label is read twice."""
import shutil
from pathlib import Path
C = Path(__file__).resolve().parent; new = C / 'copy_retry'
shutil.copytree(C / 'copy/code', new / 'code'); shutil.copytree(C / 'copy/rehearsal', new / 'rehearsal')
p = new / 'code/labels41.py'; t = p.read_text('utf-8')
a = "scene = Scene(BytesIO(self.files.get(x['path'], x['sha256']))).load() "
assert t.count(a) == 1
t = t.replace(a, "scene = Scene(BytesIO(self.again(x['path'], x['sha256']))).load() ")
a = "    def window(self, r):\n"
assert t.count(a) == 1
t = t.replace(a, """    def again(self, path, pin, tries=20):
        while True:
            tries -= 1
            try:
                return self.files.get(path, pin)
            except Refused as e:
                if str(e) != 'file_unreadable' or not tries:
                    raise
            time.sleep(3)

""" + a).replace('import sys\nfrom contextlib', 'import sys\nimport time\nfrom contextlib')
p.write_text(t, 'utf-8', newline='\n')
o = (C / 'once.py').read_text('utf-8').replace("'copy/", "'copy_retry/")
(C / 'once_retry.py').write_text(o, 'utf-8')
