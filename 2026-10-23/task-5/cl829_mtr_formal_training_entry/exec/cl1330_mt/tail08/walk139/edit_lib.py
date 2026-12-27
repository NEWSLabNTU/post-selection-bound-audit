from pathlib import Path
W=Path(__file__).resolve().parent
def edit(n,*pairs):
    p=W/n;s=p.read_text(encoding='utf-8')
    for a,b in pairs:
        assert s.count(a)==1,(n,s.count(a),a[:90]);s=s.replace(a,b)
    p.write_bytes(s.encode());compile(s,n,'exec')
