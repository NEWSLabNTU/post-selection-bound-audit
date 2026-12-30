from pathlib import Path
import hashlib,sys
src=Path(__file__).resolve()
rec=src.parent
with (rec/'editor_raw28.txt').open('x',encoding='utf8') as g:
    def show(*a):print(*a,file=g,flush=True)
    show('script',hashlib.sha256(src.read_bytes()).hexdigest())
    for file in ('plan28.py','editor_evidence28.py','editor_evidence28.txt'):
        raw=(rec/file).read_bytes()
        lines=raw.decode('utf8').splitlines()
        show(file,len(raw),'sha',hashlib.sha256(raw).hexdigest(),'lines',len(lines))
        for i,l in enumerate(lines,1):
            if file!='plan28.py':
                if file.endswith('.txt') or 'ascii' in l or 'prefix' in l or 'new=' in l or 'ck(' in l or 'open(' in l:show(i,l)
            elif i==len(lines):show(i,'last line prefix',l[:40])
            elif not l.isascii():
                show('non-ascii prefix',i,l)
                show('positions',[(j+1,hex(ord(c)),c) for j,c in enumerate(l) if ord(c)>127])
    for d in (rec,rec.parent):
        show('Get-ChildItem -LiteralPath',str(d),'-File -Name')
        show('observed files',sorted(f.name for f in d.iterdir() if f.is_file()))
    show('script after',hashlib.sha256(src.read_bytes()).hexdigest())
