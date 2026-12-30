from pathlib import Path
import hashlib,re
p=Path(r'cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md')
h='3cfbdde57f7dfade2d2ba19ef901415b99fad9455a28c3747ab02ce72bdc1258'
rr=[]
for f in p.parent.glob('CLAIMS_'+p.stem+'*.txt'):
    t=f.read_text(encoding='utf-8-sig')
    if t.strip().endswith('RESULT: PASS') and h in t.lower(): rr.append(f.name)
print("matched prior signed review",rr,"expected match")
if rr:
    v=hashlib.sha256(p.read_bytes()).hexdigest()
    print("observed",v,"expected",h)
    assert v==h
    for i,s in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
        if s.startswith('```claims'):break
        if "Dense" in s or "dense" in s: continue
        if any(z in s for z in ['0.908','NDPNet','AutoBot','Wayformer','CG ', 'CG（','N6 ','全部窗','可替换窗','事后上界','W2','0.50','0.503','已读','共用','供体']):print(i,s[:350])
