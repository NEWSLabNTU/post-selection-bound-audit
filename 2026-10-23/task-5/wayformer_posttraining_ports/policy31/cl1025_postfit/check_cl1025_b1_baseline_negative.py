from pathlib import Path
p=Path(__file__).with_name('prepare_cl1025_blindfit.py').resolve()
text=p.read_text(encoding='utf-8')
needle="base_manifest=manifest(base/'SHA256SUMS_deploy_v5.txt')"
assert text.count(needle)==1
code=text.replace(needle,needle+"\nbase_manifest['cl449/__init__.py']='0'*64")
try:
    exec(compile(code,str(p),'exec'),{'__file__':str(p)})
except ValueError as e:
    kind,name,actual,expected=e.args[0]
    assert kind=='baseline' and name=='cl449/__init__.py' and actual!=expected and expected=='0'*64
    print('B-1 modified one expected baseline digest:',name,'observed',actual,'expected',expected,'REFUSED before write')
else:
    raise RuntimeError('B-1 unexpectedly accepted')
