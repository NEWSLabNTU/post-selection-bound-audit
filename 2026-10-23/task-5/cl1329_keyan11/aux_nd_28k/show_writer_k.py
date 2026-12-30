from pathlib import Path
R=Path(__file__).resolve().parent/'records'
print((R/'writer_first_k.txt').read_text(encoding='utf-8-sig'))
for i,s in enumerate((R/'writer_k.js.txt').read_text(encoding='utf-8-sig').splitlines(),1):
    if chr(96) in s:
        print(i,s)
        print([(j,repr(s[j-1:j+1])) for j,c in enumerate(s) if c==chr(96)])
for f in ('scope_k.py','scope_k_e1.py','records/scope_k.txt'):
    print(f,(R.parent/f).exists())
