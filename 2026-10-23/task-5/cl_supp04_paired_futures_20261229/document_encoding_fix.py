from pathlib import Path
import difflib,hashlib
root=Path(__file__).resolve().parent
first=root/'document_repair.py'
second=root/'document_repair_utf8.py'
data=first.read_bytes()
def eq(name,a,b):
    print(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(name)
eq('source',hashlib.sha256(data).hexdigest(),'231de54a5ddb198f45abf4406002c2e9ba6750acb1c2ed8059bbfb97b793dc3f')
marker=b'from itertools import islice\n'
eq('insertion location',data.count(marker),1)
instruction=b"sys.stdout.reconfigure(encoding='utf-8')\n"
new=data.replace(marker,marker+instruction)
eq('unchanged with insertion removed',new.replace(instruction,b'')==data,True)
with second.open('xb') as f:f.write(new)
diff=b''.join(difflib.diff_bytes(difflib.unified_diff,data.splitlines(True),new.splitlines(True),first.name.encode(),second.name.encode()))
with (root/'records/admin_repair/formatter.diff').open('xb') as f:f.write(diff)
print(diff.decode('utf8'))
print('new',second.name,hashlib.sha256(second.read_bytes()).hexdigest())
