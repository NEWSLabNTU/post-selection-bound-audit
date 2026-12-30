from pathlib import Path
D=Path(__file__).resolve().parent
for path,words in [('records/verify_abwf_l.txt',['slots observed','exit observed']),
                   ('PLAN_ABWF_PC.md',['叶名']),('verify_abwf_l.py',['constants','names','slots']),
                   ('receive_nd_v2.py',['claimed_nd_site.json','admin_nd_site.json']),
                   ('bind_abwf_l.py',['claimed_nd_site.json','admin_nd_site.json','tag ='])]:
    for i,line in enumerate((D/path).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(w in line for w in words):
            print(path,i,repr(line))
