"""Only the referenced v5 claims and text, compared with the v4 owner reference. python -B -u version.py"""
from pathlib import Path
from hashlib import sha256
import difflib,sys
print(sys.version)
f=Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md')
ex='35c3e7eae713dbf8d2cb92f5da2d8dc1caac2ecfd4c8819458aca6e7806f5f8a'
r4=Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r4_PAIRED_FUTURES.md')
ok=[]
for tail in ['','_2','_3']:
    p=f.with_name('CLAIMS_'+f.stem+tail+'.txt')
    raw=p.read_bytes();s=raw.decode('utf-8-sig').splitlines()
    if 'draft sha256 after fill: '+ex in s:
        print('matching claim',p.name,sha256(raw).hexdigest(),'digest expected',ex,'observed',[k for k in s if k.startswith('draft sha256 after fill:')],'expected RESULT: PASS observed',s[-1])
        assert s[-1]=='RESULT: PASS'
        ok.append(p)
    else:print('different version, excluded from basis',p.name)
print('expected at least one matching receipt observed',len(ok))
assert ok
for k,h in [(f,ex),(r4,'66ace6ee7889ae70313824b01a0886d7913ce893c63ed02a06f94ec553149fcd')]:
    a=sha256(k.read_bytes()).hexdigest()
    print('expected',h,'observed',a)
    assert a==h
v=lambda p:p.read_text(encoding='utf-8-sig').split(chr(96)*3+'claims')[0].splitlines()
old,new=v(r4),v(f)
for op,i,j,a,b in difflib.SequenceMatcher(None,old,new,autojunk=False).get_opcodes():
    if op=='equal':continue
    print('CHANGE',op,'old',i+1,j,'new',a+1,b)
    for k in range(a,b):print(k+1,new[k][:720])
print('V4 and V5 prose line counts',len(old),len(new),'scope text only. New claims read as metadata, not rerun.')