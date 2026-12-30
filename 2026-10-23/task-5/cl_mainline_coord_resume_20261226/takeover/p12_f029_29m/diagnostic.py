from pathlib import Path
d=Path(__file__).resolve().parent
h=d.parents[2]/'cl1329_keyan11/primary_29a/p12_29h'
for file,terms in ((d/'records/full.txt',()),(d/'full29.py',('import ','t.dense','verify29')), (d/'verify29.py',('def dense','__main__')),(d/'f029.py',('sys.path','import supervise')), (h/'r4/entry_h.py',('p12_bridge.py','sys.path','SOURCES'))):
    lines=file.read_text(encoding='utf-8-sig').splitlines()
    print(file)
    for n,row in enumerate(lines,1):
        if n>len(lines)-10 if not terms else any(x in row for x in terms):
            print(n,row)

