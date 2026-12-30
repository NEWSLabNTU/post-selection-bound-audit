from pathlib import Path
d=Path(__file__).resolve().parent
for p in (d/'check_bridge.py',d/'records'/'check_bridge.txt'):
    print(p)
    for n,s in enumerate(p.read_text(encoding='utf-8-sig').splitlines(),1):
        if p.suffix=='.txt' and n>=50 or p.suffix=='.py' and any(k in s for k in ('read','def take','test_boundary','return x,data','raw(','for k in ref','^Q')):
            print(n,s)
