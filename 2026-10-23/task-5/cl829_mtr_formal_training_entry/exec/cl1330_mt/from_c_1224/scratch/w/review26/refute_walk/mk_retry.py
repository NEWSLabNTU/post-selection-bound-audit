import shutil
from pathlib import Path
C = Path(__file__).resolve().parent
shutil.copytree(C / 'code', C / 'code_retry')
p = C / 'code_retry/labels41.py'; t = p.read_text('utf-8')
a = "        scene = Scene(BytesIO(self.files.get(x['path'], x['sha256']))).load()       # the bytes that were hashed\n"
assert t.count(a) == 1
t = t.replace(a, """        for left in range(19, -1, -1):                   # not one byte of it was given out yet
            try:
                data = self.files.get(x['path'], x['sha256'])
                break
            except Refused as e:
                if str(e) != 'file_unreadable' or not left:
                    raise
            time.sleep(3)
        scene = Scene(BytesIO(data)).load()              # the bytes that were hashed
""")
t = t.replace('import sys\nfrom contextlib', 'import sys\nimport time\nfrom contextlib')
p.write_text(t, 'utf-8', newline='\n')
