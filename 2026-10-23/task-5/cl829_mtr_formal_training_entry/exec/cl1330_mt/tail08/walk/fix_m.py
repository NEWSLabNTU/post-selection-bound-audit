from pathlib import Path
T=Path(__file__).resolve().parents[1]
def edit(p,a,b):
    s=p.read_text(encoding='utf-8');assert s.count(a)==1,(p.name,s.count(a));p.write_bytes(s.replace(a,b).encode())
edit(T/'ocert_src_r3/build.py',"('ocert'+s+'_r2')","('ocert'+s+'_r3')")
edit(T/'ocert_src_r3/share.py',"    if not g['s08_expected']:return","    if o=='absent' and not g['s08_expected']:return")
edit(T/'walk/pack_ocert.py',"('ocert'+s+'_r2')","('ocert'+s+'_r3')")
print('ok')
