from pathlib import Path
import hashlib
s=Path(__file__).resolve()
d=s.parent
with (d/'binding_raw.txt').open('x',encoding='utf8') as out:
    def show(*x):print(*x,file=out,flush=True)
    show('script',hashlib.sha256(s.read_bytes()).hexdigest())
    for name in ('check_resource.py','bind_resource_fixture.py','bind_resource_fixture.txt'):
        data=(d/name).read_bytes()
        show(name,hashlib.sha256(data).hexdigest())
        for i,x in enumerate(data.decode('utf8').splitlines(),1):
            if 'CLAIMS_PLAN_RESOURCE_27.txt' in x or 'save(' in x or 's.count(a)' in x or i==92:show(i,x)
    show('directory command',r'Get-ChildItem -LiteralPath .\records -Filter *bound*')
    show('bound names',list(d.glob('*bound*')))
    show('script',hashlib.sha256(s.read_bytes()).hexdigest())
