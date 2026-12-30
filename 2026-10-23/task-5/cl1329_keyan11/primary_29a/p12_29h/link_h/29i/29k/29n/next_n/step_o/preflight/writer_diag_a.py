from pathlib import Path
import hashlib
d=Path(__file__).resolve().parent
for item in ('records/writer_a_first.txt','records/writer_a_source.txt','PRECHECK_SCOPE.txt','preflight_o.py','admission_o.py'):
    p=d/item
    print(item,p.is_file())
    if p.is_file():
        data=p.read_bytes()
        print(item,len(data),hashlib.sha256(data).hexdigest())
        if item.startswith('records/'):
            s=data.decode('utf8')
            for i,line in enumerate(s.splitlines(),1):print(i,line)
            if 'reprice' in s:
                i=s.index('reprice')
                print('literal bytes near reprice',list(data[i-4:i+12]))
print('directory',d)
for p in d.iterdir():print(p.name)
